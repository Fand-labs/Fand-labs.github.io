p='index.html'
s=open(p,encoding='utf-8').read()
old='The current public projects are RedCore, an AMD hardware monitor for Windows (Ryzen CPUs and Radeon GPUs), and VeloCopy, a fast file copy and transfer utility for Windows. Both are written in C# for .NET 10 and published on GitHub with source code and releases.'
new='The current public projects are RedCore, an AMD hardware monitor for Windows; VeloCopy, a fast file copy and transfer utility; PowerControl, a CPU power profile switcher; and Net Speed Monitor, a real-time network speed overlay.'
s=s.replace(old,new)
open(p,'w',encoding='utf-8').write(s)
print('ok')
