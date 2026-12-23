import sys,os; S=sys.argv[1]; sys.path.insert(0,S+'/film')
from PIL import Image
from grade import grade
O='/home/user/my-website/public/img/desk/'; os.makedirs(O,exist_ok=True)
for n,s in dict(criminal='criminal-bail',property='property-civil',family='family-divorce',cheque='cheque-bounce',consumer='consumer',employment='employment-contracts').items():
    f=f'{S}/obj/f-{n}.png'; f=f if os.path.exists(f) else f'{S}/obj/t-{n}-a.png'
    im=Image.open(f).convert('RGB').resize((1500,1000),3); im.save(O+s+'.webp',quality=80,method=6); im.resize((640,427),1).save(O+s+'-s.webp',quality=76,method=6)
