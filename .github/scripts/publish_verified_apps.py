"""Publish the checksum-pinned Android test bundle with matching Linux packages."""
from pathlib import Path
import zipfile,hashlib,json,os,re,subprocess,tempfile,shutil

PRIOR_APKS={
    "ButSystem.apk": [
        "com.dedsec.butsystem",
        "1",
        "1.0.0",
        "f0a1d56358482b3d7b9bbf7eb12b7b94b92fd42577a750b1394ba558657d6627"
    ],
    "Connections.apk": [
        "com.dedsec.connections",
        "4",
        "1.0.3",
        "78d67ef6c332cc12336a94414d5cf4044e1f4cae4e239f41b666b16a69adb20f"
    ],
    "DeadMansSwitch.apk": [
        "com.dedsec.deadmansswitch",
        "2",
        "1.0.1",
        "96520476a8b2a5256d196278609d95cdcc87b4ece86f37c401b757628f007165"
    ],
    "DedSecsServer.apk": [
        "com.dedsec.server",
        "4",
        "1.0.3",
        "759debb84362ab9954a0862b616a978c152377a971687e047523c16c65ef86bd"
    ],
    "DevicesFinder.apk": [
        "com.dedsec.devicesfinder",
        "4",
        "1.0.3",
        "2e31c9bb4efc21d6e2673f0d48a1c57f623bd2e57b80e97397845bda5a2f2f56"
    ],
    "DigitalFootprintFinder.apk": [
        "com.dedsec.digitalfootprint",
        "4",
        "1.0.3",
        "496baff9e7208974de00c6a5c9dcff764d37a9a5d0f80d73d06dc7aceabf2fab"
    ],
    "SimpleWebsitesCreator.apk": [
        "com.dedsec.webcreator",
        "4",
        "1.0.3",
        "c5b0c7fa79c95ef56e11f4b57b272db52b27c0c3fad73959638b26daf28fb8fb"
    ],
    "DedSecsNetwork-debug.apk": [
        "com.dedsec.network",
        "2",
        "1.0.1",
        "24e8d78c9a9d44f27475cdc16f8b0e145dcaba71da60dfbd55a84a6c61463f3b"
    ],
    "PhoneSpecs-debug.apk": [
        "com.dedsec.phonespecs",
        "1",
        "1.0.0",
        "24e8d78c9a9d44f27475cdc16f8b0e145dcaba71da60dfbd55a84a6c61463f3b"
    ]
}

def call(*args):
    return subprocess.check_output(args,text=True).strip()

def run(*args):
    subprocess.run(args,check=True)

def require(condition,message):
    if not condition: raise ValueError(message)

def sha(path):
    with path.open('rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()

def verify_terminal_runtime(apk,abis):
    paths=set(apk.namelist())
    require('assets/packages/common.zip' in paths,'Missing shared Terminal data')
    indexes={p for p in paths if p.startswith('assets/packages/') and p.endswith('.json')}
    require(indexes=={f'assets/packages/{abi}.json' for abi in abis},'Incorrect Terminal package indexes')
    for abi in abis:
        require({f'lib/{abi}/libdedsecpty.so',f'lib/{abi}/libdst_bash.so',
                 f'assets/packages/{abi}.zip'} <= paths,'Incomplete Terminal runtime for '+abi)
        catalog=json.loads(apk.read(f'assets/packages/{abi}.json'))['packages']
        require(len(catalog)==53 and {'bash','python','git','tmux','python-pip','micro','bat','7zip'}<=catalog.keys(),'Unexpected Terminal catalog')

def validate_config(cfg):
    tag=cfg['tag']
    rows=cfg['assets']
    scripts=cfg['scripts']
    require(re.fullmatch(r'apps-v[0-9]+\.[0-9]+\.[0-9]+-test-[0-9]+',tag),'Unexpected tag')
    require(cfg['sourceTag']=='launcher-'+tag[5:].replace('-test-', '-arm-'),'Unexpected source build')
    require(len(rows)==33 and sum(a['platform']=='Android' for a in rows)==16 and sum(a['platform']=='Linux' for a in rows)==17,'Incomplete catalogue')
    require({a['filename']:a['path'] for a in scripts}=={'Android-Savior.py':'Scripts/Developer Base/Android Savior.py','Android-Savior-el.py':'Scripts/Ελληνική Έκδοση/Βάση Προγραμματιστή/Android Savior.py'},'Unexpected scripts')
    require(len({a['filename'] for a in rows+scripts})==len(rows)+len(scripts),'Duplicate name')
    for a in rows+scripts:
        require(re.fullmatch('[a-zA-Z0-9][a-zA-Z0-9._-]+',a['filename']) and re.fullmatch('[a-f0-9]{64}',a['sha256']) and 0<a['bytes']<2**31,'Invalid file metadata')
    require(re.fullmatch(r'dedsec-desktop-linux-v0[.]2[.]6-test-[0-9]+',cfg['linuxTag']), 'Unexpected desktop tag')
    require([a["filename"] for a in rows[:3]]==['DedSec-Launcher-3.3.154-ARM64.apk','DedSec-Launcher-3.3.154-ARM.apk','DedSec-Terminal-0.15.apk'], 'Missing ARM variants or Terminal')
    for i,a in enumerate(rows):
        prefix='https://github.com/dedsec1121fk/'
        release='Android-Apps/releases/download/'+cfg['sourceTag'] if i<3 else 'DedSec-Project/releases/download/apps-v3.3.149-test-52614835104'
        if a.get('platform')=='Linux':
            release='Android-Apps/releases/download/'+cfg['linuxTag']
            require(a['version']=='0.2.6' and (a['filename']=='DedSecDesktop-Linux.tar.gz' or re.fullmatch(r'dedsec-[a-z-]+_0\.2\.6_(all|amd64)\.deb',a['filename'])),'Wrong Linux package')
        require(a['url']==prefix+release+'/'+a['filename'],'Unexpected source URL')
        require((a['platform']=='Android')==a['filename'].endswith('.apk'),'Wrong package type')

def publish():
    repo=os.environ['GITHUB_REPOSITORY']
    require(repo=='dedsec1121fk/DedSec-Project' and os.environ['GITHUB_REF']=='refs/heads/main','Wrong destination')
    cfg=json.loads(Path('.github/verified-apps-release.json').read_text())
    # Retain the immutable historical request while following the repository rename.
    for asset in cfg['assets']:
        asset['url'] = asset['url'].replace('https://github.com/dedsec1121fk/DedSec/releases/download/', 'https://github.com/dedsec1121fk/DedSec-Project/releases/download/', 1)
    validate_config(cfg)
    tag=cfg['tag']
    rows=cfg['assets']; scripts=cfg['scripts']
    def api(path):return json.loads(call('gh','api','repos/'+repo+'/'+path))
    title='DedSec Apps '+cfg['launcherVersion']+' · Android and Linux'
    require(tag.startswith("apps-v"+cfg["launcherVersion"]+"-test-"),"Launcher version mismatch")
    notes=Path('Apps/Release-Notes')/(cfg['launcherVersion']+'.md')
    def release():
        candidates=[r for r in api('releases?per_page=100') if r['tag_name']==tag or
                    (r['draft'] and r['name']==title and r['target_commitish']==cfg.get('draftCommit'))]
        require(len(candidates)<=1,'Ambiguous release')
        return candidates[0] if candidates else None
    def change(method,path,**data):
        response=subprocess.check_output(['gh','api','--method',method,'repos/'+repo+'/'+path,'--input','-'],
            input=json.dumps(data).encode('utf-8'))
        return json.loads(response)
    def upload(rid,path):
        import http.client
        connection=http.client.HTTPSConnection('uploads.github.com',timeout=480)
        try:
            headers={'User-Agent':'DedSec-Release','Content-Type':'application/octet-stream',
                     'Content-Length':str(path.stat().st_size),'Authorization':'Bearer '+os.environ['GH_TOKEN']}
            with path.open('rb') as body:
                connection.request('POST',f'/repos/{repo}/releases/{rid}/assets?name={path.name}',body,headers)
                response=connection.getresponse()
                require(response.status==201,f'Upload failed {path.name} HTTP {response.status}')
                return json.loads(response.read())
        finally:
            connection.close()
    def assets(rid):return {a['name']:a for a in api(f'releases/{rid}/assets?per_page=100')}
    def valid(item,row):
        return item and item['state']=='uploaded' and item['size']==row['bytes'] and item.get('digest')=='sha256:'+row['sha256']
    tools=Path(os.environ['ANDROID_HOME'])/'build-tools'
    signer=tools/'36.0.0'/'apksigner'
    if not signer.is_file():
        run('sdkmanager', 'build-tools;36.0.0')
    with tempfile.TemporaryDirectory() as work:
        paths={}
        for i,a in enumerate(rows+scripts):
            path=Path(work)/a['filename']
            if i>=len(rows):shutil.copyfile(a['path'],path)
            else:run('curl','-fsSL','--retry','3','--max-time','600','--proto','=https','--proto-redir','=https','-o',str(path),a['url'])
            require(path.stat().st_size==a['bytes'] and sha(path)==a['sha256'],'Source checksum mismatch '+path.name)
            if a.get('platform')=='Linux':
                if path.suffix=='.deb':
                    require(call('dpkg-deb','-f',path,'Version')==a['version'],'Linux version mismatch '+path.name)
                    inventory=call('dpkg-deb','-c',path)
                else:
                    inventory=call('tar','-tzf',path)
                require(not re.search(r'(?i)f-?droid|[.]apk(?:$|\s)|heliboard|fennec|thunderbird|com[.]termux',inventory),'Unexpected Android package in Linux '+path.name)
            if path.suffix=='.apk':
                cert=call(signer,'verify','--print-certs',path)
                if i>=7:
                    pkg,code,version,fingerprint=PRIOR_APKS[path.name]
                    require(fingerprint in cert,"Standalone certificate changed")
                    meta=call(signer.with_name("aapt"),"dump","badging",path).splitlines()[0]
                    require(a["version"]==version and f"name='{pkg}'" in meta and
                            f"versionCode='{code}'" in meta and f"versionName='{version}'" in meta,
                            "Incorrect standalone identity or version")
                    print("Verified:",meta,flush=True)
                if i<7:
                    require('8468565a2fbeabcf83725e3db0a71784c2fd0171dcf7705daef8a8a39177980d' in cert,'TEST certificate mismatch')
                    meta=call(signer.with_name('aapt'),'dump','badging',path).splitlines()[0]
                    require("versionName='"+a['version']+"'" in meta,'Version mismatch')
                    if i<2:
                        expected_abis={'arm64-v8a'} if i==0 else {'arm64-v8a', 'armeabi-v7a'}
                        require("name='com.dedsec.applauncher'" in meta and "versionCode='174'" in meta,'Wrong launcher identity')
                        with zipfile.ZipFile(path) as apk:
                            libs={entry.split('/')[1] for entry in apk.namelist() if entry.startswith("lib/") and entry.endswith(".so")}
                            require(libs==expected_abis,'Unexpected native ABIs')
                            verify_terminal_runtime(apk, expected_abis)
                    if i==2:
                        require("name='com.dedsec.terminal'" in meta and "versionCode='15'" in meta,'Wrong terminal identity')
                        with zipfile.ZipFile(path) as apk:
                            verify_terminal_runtime(apk, {'arm64-v8a','armeabi-v7a','x86','x86_64'})
                    print('Verified:',meta,flush=True)
            paths[path.name]=path
        archive=cfg['launcherZip']
        apk=rows[0]
        require(archive['filename']==apk['filename'][:-4]+'.zip' and archive['url']==apk['url'][:-4]+'.zip','Unexpected launcher ZIP')
        path=Path(work)/archive['filename']
        run('curl','-fsSL','--retry','3','--max-time','600','--proto','=https','--proto-redir','=https','-o',str(path),archive['url'])
        require(path.stat().st_size==archive['bytes'] and sha(path)==archive['sha256'],'Launcher ZIP mismatch')
        with zipfile.ZipFile(path) as z:
            require(z.namelist()==[apk['filename']] and z.infolist()[0].file_size==apk['bytes'],'Unexpected ZIP payload')
            with z.open(apk['filename']) as stream:
                require(hashlib.file_digest(stream,'sha256').hexdigest()==apk['sha256'],'Launcher ZIP contains a different APK')
        paths[path.name]=path
        checksum=Path(work)/'SHA256SUMS.txt'
        checksum.write_text(''.join(a['sha256']+'  '+a['filename']+'\n' for a in rows+scripts+[archive]))
        paths[checksum.name]=checksum
        expected=rows+scripts+[archive,dict(filename=checksum.name,bytes=checksum.stat().st_size,sha256=sha(checksum))]
        rel=release()
        if not rel:
            rel=change('POST','releases',tag_name=tag,target_commitish=os.environ['GITHUB_SHA'],
                       name=title,draft=True,prerelease=True,make_latest='false',
                       body=notes.read_text(encoding='utf-8').strip() if notes.is_file() else 'Signed preview. Android launcher and standalone packages, both Android Savior scripts and Linux 0.2.6 packages. Verify SHA256SUMS.txt before installing. Android emulator testing does not cover every phone. / Εφαρμογές Android, δύο εκδόσεις του script Android Savior και πακέτα Linux 0.2.6. Ελέγξτε το SHA256SUMS.txt πριν από την εγκατάσταση.')
        rid=rel['id']
        print('Release',rid,rel['tag_name'],rel['draft'],rel['prerelease'],rel['target_commitish'],flush=True)
        require(rel['name']==title,'Unexpected release title')
        if rel['draft']:
            require(rel['target_commitish'] in {cfg.get('draftCommit'),os.environ['GITHUB_SHA']} or
                    (rel['tag_name']==tag and rel['author']['login']=='github-actions[bot]'),'Unexpected draft target')
        else:
            require(rel['tag_name']==tag and rel['prerelease'],'Unexpected public release')
        before=assets(rid)
        for row in expected:
            name=row['filename']
            if name in before:require(valid(before[name],row),'Different asset already present '+name)
            else:
                require(rel['draft'],'Cannot modify published release')
                require(valid(upload(rid,paths[name]),row),'Upload mismatch '+name)
                print('Confirmed upload',name,flush=True)
        after=assets(rid)
        require(set(after)==set(paths) and all(valid(after.get(a['filename']),a) for a in expected),'Incomplete or unexpected upload')
        if rel['draft']:
            change('PATCH',f'releases/{rid}',tag_name=tag,draft=False,prerelease=True,make_latest='false')
        final=api(f'releases/{rid}')
        require(not final['draft'] and final['prerelease'] and final['tag_name']==tag,'Unexpected published state')
        for a in expected:
            name=a['filename']
            target=f'https://github.com/{repo}/releases/download/{tag}/{name}'
            dest=Path(work)/'readback'
            run('curl','-fsSL','--retry','4','--retry-all-errors','--max-time','600','--proto','=https','--proto-redir','=https','-o',dest,target)
            require(dest.stat().st_size==a['bytes'] and sha(dest)==a['sha256'],'Readback mismatch '+name)
            print('Public download verified:',name,flush=True)
            dest.unlink()
        print('Published',tag,rid,flush=True)

if __name__=='__main__':publish()
