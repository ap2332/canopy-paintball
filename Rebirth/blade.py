import numpy as np,cv2
Y,X=np.mgrid[:2048,:2048].astype('f4')/2048;X=X*2-1;W=abs(X);R=np.random.default_rng(30)
def cloud(n):return cv2.resize(R.normal(size=(n,n)).astype('f4'),(2048,2048),interpolation=cv2.INTER_CUBIC)
F=Y-.12*W-.051*X*X+.009*np.sin(11*X+Y*22)+.001*cloud(30);V=np.exp(-abs(np.sin(74*F)) * 12);M=np.exp(-W*68);A=(.53+.21*Y+.043*cloud(9)+.036*cloud(51)+.02*cloud(350)+.017*cloud(2048)+.063*np.sin(510*F)+.034*np.sin(1090*F)+.32*V+.72*M-.13*W);col=np.stack([A*72,A*164,A*89+53*M],2);cv2.imwrite('blade.png',np.uint8(np.clip(col,0,255)));cv2.imwrite('ridge.png',np.uint8(np.clip(A*95+V*55+M*76,0,255)))
