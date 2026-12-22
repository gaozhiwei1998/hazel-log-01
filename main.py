import os,re
i,=os.listdir('/input')
open('/output/'+i[:-2]+'out','w').write(str(sum(map(int,re.findall(r'took=(\d+)ms',open('/input/'+i).read())))))