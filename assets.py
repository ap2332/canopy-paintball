import concurrent.futures as cf,subprocess as sp,json,pathlib
names=['brown_mud_leaves_01','forest_ground_04','bark_brown_02','mossy_rock','moss_wood','fern_02']
def fetch(url,path):
 if not pathlib.Path(path).exists():sp.run(['curl','-fsSL','--retry','3',url,'-o',path],check=True)
def asset(n):
 fetch('https://api.polyhaven.com/files/'+n,n+'.json');j=json.load(open(n+'.json'))
 if n=='fern_02':
  g=j['gltf']['1k']['gltf'];fetch(g['url'],'fern.gltf');fetch(g['include']['fern_02.bin']['url'],'fern.bin');fetch(g['include']['textures/fern_02_diff_1k.jpg']['url'],n+'.jpg');return
 for k in ['Diffuse','nor_gl']:
  fetch(j[k]['1k']['jpg']['url'],n+('' if k=='Diffuse' else '_n')+'.jpg')
if __name__=='__main__':
 with cf.ThreadPoolExecutor(5) as pool:list(pool.map(asset,names))
