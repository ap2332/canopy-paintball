import json,subprocess as sp,concurrent.futures as cf,os,hashlib
names=['bark_brown_02','brown_mud_leaves_01','mossy_rock','moss_wood','forest_ground_04']
def load(job):
 n,k=job;file=n+'_'+k+'.jpg';res='4k' if n in names[:2] else '2k';d=json.load(open('../'+n+'.json'))[k][res]['jpg'];
 for i in range(3):
  if not os.path.exists(file) or hashlib.md5(open(file,'rb').read()).hexdigest()!=d['md5']:sp.run(['curl','-fsSL','--retry','2',d['url'],'-o',file]);continue
  print(file,res,flush=True);return
 raise Exception(file)
if __name__=='__main__':
 with cf.ThreadPoolExecutor(4) as pool:list(pool.map(load,[(n,k) for n in names for k in ['Diffuse','Rough','nor_gl','Displacement']]))
