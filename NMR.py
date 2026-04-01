import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
import os
import os.path
import time as t
import shutil
import subprocess
params = {'legend.fontsize': 'xx-large',
            'figure.figsize': (16,9),
            'axes.labelsize': 'xx-large',
            'axes.titlesize': 'xx-large',
            'xtick.labelsize': 'xx-large',
            'ytick.labelsize': 'xx-large'}
plt.rc('figure',figsize=(16,9))

def deffects2(x,A,tau,b,A1,tau1,b1):
    return A*np.exp(-np.power(x/tau,b))+A1*np.exp(-np.power(x/tau1,b1))

def deffects(x,A,tau,b):
     return A*np.exp(-np.power(x/tau,b))  

def deffectsexp(x,A,tau):
     return A*np.exp(-x/tau) 

ID       = '11'
path     = "/home/fernando/Nextcloud/Papers/Fillers/Devul/"
#path     = "/home/fernando/Papers/Fillers/BIRLACARBON2019/"
thispath = "/home/fernando/Papers/NMRsoftware/"
name     = "_DQ_rd048_80C"
files    = str(ID)+name+".txt"
filename = path+files

data     = np.loadtxt(filename)

time = data[:,0]
Iref = data[:,1]
IDQ  = data[:,2]
del data

test = True

if test:
    fig1 = plt.figure()
    plt.plot(time,Iref,'ks',label='Iref')
    plt.plot(time,IDQ,'rs',label='IDQ')
    plt.xlim(left=0)
    plt.ylim(bottom=0)
    plt.xlabel('Time (ms)')
    plt.ylabel('I (a.u.)')
    plt.title('Not normalized NMR intensity signal')
    plt.legend()
    plt.show()

IDQ  = IDQ/Iref[0]
Iref = Iref/Iref[0]

if test:
    fig2 = plt.figure(figsize=(16,9))
    plt.plot(time,Iref,'ks',label='Iref')
    plt.plot(time,IDQ,'rs',label='IDQ')
    plt.xlim(left=0)
    plt.ylim(bottom=0)
    plt.xlabel('Time (ms)')
    plt.ylabel('I')
    plt.title('Normalized NMR intensity signal')
    plt.legend()
    plt.show()

IsumDQ = Iref + IDQ
IsubDQ = Iref - IDQ

if test:
    fig3 = plt.figure()
    ax = fig3.add_subplot(1,1,1)
    ax.set_yscale('log')
    plt.plot(time,IsubDQ,'ks',label='IsubDQ')
    plt.xlim(left=0)
    plt.ylim(top=1)
    plt.xlabel('Time (ms)')
    plt.ylabel('IsubDQ')
    plt.title('Normalized Iref - IDQ NMR intensity signal')
    plt.legend()
    plt.show()

if test:
    model = str(input('exp: fixed exponent, sng: Single Defect Model, db: Double Defect Model. '))
    if model == '':
        model = 'exp'

if not test:
    model = 'exp'

if test:
    primetime  = float(input('Choose the first point where the regression will take place. Time = '))
    primetime2 = input('Choose the last point where the regression will take place. Time = ')
    if primetime2 == '':
        primetime2 = max(time)
        print(primetime2)

if not test:
    primetime = 5
primetime2=float(primetime2)

if model=='db':
    print('You chose double!')
    params, covar = curve_fit(deffects2, time[(time>primetime) & (time<primetime2)], IsubDQ[(time>primetime) & (time<primetime2)])
    A       = params[0]
    tau     = params[1]
    b       = params[2]

    Aerr    = covar[0,0]
    tauerr  = covar[1,1]
    berr    = covar[2,2]

    A1      = params[3]
    tau1    = params[4]
    b1      = params[5]
    A1err   = covar[3,3]
    tau1err = covar[4,4]
    b1err   = covar[5,5]
elif model=='sng':
    params, covar = curve_fit(deffects, time[(time>primetime) & (time<primetime2)], IsubDQ[(time>primetime) & (time<primetime2)])
    A       = params[0]
    tau     = params[1]
    b       = params[2]

    Aerr    = covar[0,0]
    tauerr  = covar[1,1]
    berr    = covar[2,2]

    A1      = 0
    A1err   = 0
    print('You chose single!')
elif model=='exp':
    params, covar = curve_fit(deffectsexp, time[(time>primetime) & (time<primetime2)], IsubDQ[(time>primetime) & (time<primetime2)])
    b       = 1
    berr    = 0
    A       = params[0]
    tau     = params[1]

    Aerr    = covar[0,0]
    tauerr  = covar[1,1]

    A1      = 0
    A1err   = 0
    print('You chose single fixed!')
else:
    raise ValueError

if test:
    fig4 = plt.figure()
    ax = fig4.add_subplot(1,1,1)
    ax.set_yscale('log')
    plt.plot(time,IsubDQ,'ks',label='IsubDQ')
    if model=='db':
        plt.plot(time[(time>primetime) & (time<primetime2)],deffects2(time[(time>primetime) & (time<primetime2)],A,tau,b,A1,tau1,b1),'r',label='Model')
    elif model=='sng':
        plt.plot(time[(time>primetime) & (time<primetime2)],deffects(time[(time>primetime) & (time<primetime2)],A,tau,b),'r',label='Model')
    elif model=='exp':
        plt.plot(time[(time>primetime) & (time<primetime2)],deffectsexp(time[(time>primetime) & (time<primetime2)],A,tau),'r',label='Model')
    #plt.xlim(right=60)
    plt.xlabel('Time (ms)')
    plt.ylabel('IsubDQ')
    plt.title('Normalized deffects NMR intensity signal')
    if model=='db':
        plt.text(0.65*plt.xlim()[1],0.7*plt.ylim()[1],r"$A = %f , %f \pm %f , %f$" % (A,A1,Aerr,A1err),{'fontsize': 15})
        plt.text(0.65*plt.xlim()[1],0.55*plt.ylim()[1],r"$\tau = %f , %f \pm %f , %f$" % (tau,tau1,tauerr,tau1err),{'fontsize': 15})
        plt.text(0.65*plt.xlim()[1],0.4*plt.ylim()[1],r"$b = %f , %f \pm %f , %f$" % (b,b1,berr,b1err),{'fontsize': 15})
        plt.text(0.65*plt.xlim()[1],0.25*plt.ylim()[1],r"$I_{deff} = A\cdot e^{-\left(\frac{t}{\tau}\right)^b} + A_1\cdot e^{-\left(\frac{t}{\tau_1}\right)^{b_1}}$",{'fontsize': 25})
    elif model=='sng':
        plt.text(0.65*plt.xlim()[1],0.7*plt.ylim()[1],r"$A = %f \pm %f$" % (A,Aerr),{'fontsize': 15})
        plt.text(0.65*plt.xlim()[1],0.55*plt.ylim()[1],r"$\tau = %f \pm %f$" % (tau,tauerr),{'fontsize': 15})
        plt.text(0.65*plt.xlim()[1],0.4*plt.ylim()[1],r"$b = %f \pm %f$" % (b,berr),{'fontsize': 15})
        plt.text(0.65*plt.xlim()[1],0.25*plt.ylim()[1],r'$I_{deff} = A\cdot e^{-\left(\frac{t}{\tau}\right)^b}$',{'fontsize': 25})
    elif model=='exp':
        plt.text(0.65*plt.xlim()[1],0.7*plt.ylim()[1],r"$A = %f \pm %f$" % (A,Aerr),{'fontsize': 15})
        plt.text(0.65*plt.xlim()[1],0.55*plt.ylim()[1],r"$\tau = %f \pm %f$" % (tau,tauerr),{'fontsize': 15})
        plt.text(0.65*plt.xlim()[1],0.4*plt.ylim()[1],r"$b = %f \pm %f$" % (1,0),{'fontsize': 15})
        plt.text(0.65*plt.xlim()[1],0.25*plt.ylim()[1],r'$I_{deff} = A\cdot e^{-\left(\frac{t}{\tau}\right)^b}$',{'fontsize': 25})
    plt.legend()
plt.show()

if model=='db':
    IsDQ = IsumDQ - deffects2(time,A,tau,b,A1,tau1,b1)
elif model=='sng':
    IsDQ = IsumDQ - deffects(time,A,tau,b)
elif model=='exp':
    IsDQ = IsumDQ - deffectsexp(time,A,tau)
InDQ = IDQ/IsDQ

maxindex = np.where(InDQ == max(InDQ[(time<10) & (InDQ<0.6) & (InDQ>0)]))[0]
cutpoint = InDQ[maxindex-1]
cutpoint = [0.5]
#cutpoint = [InDQ[42]]
print('Cut point for Fast Tikhonov regularization: %f' % cutpoint[0])
#print('Covariance: %f' % (1-np.linalg.det(covar)))
if test:
    fig5 = plt.figure(figsize=(16,9))
    plt.plot(time,InDQ,'ks',label='InDQ')
    plt.axhline(0.5,c='red')
    plt.xlim(left=0,right=20)
    plt.ylim(bottom=0,top=0.6)
    plt.xlabel('Time (ms)')
    plt.ylabel('InDQ')
    plt.title('Normalized Multiple Quantum NMR intensity signal')
    plt.legend(loc='upper right')
    plt.show()

np.savetxt('ftikreg.dat',np.transpose([time,InDQ]))
print('')
print('New ftikreg.dat file was created succesfully.')
print('')

pars = open('ftikreg.par').read().splitlines()
pars[0] = files + '     FILENAME'
print('ftikreg.par FILENAME was modified succesfully.')
print('')

pars[6] = str(cutpoint[0]) + '       CUT  (0.45 is recommended for Gauss Kernel) '
print('ftikreg.par CUTPOINT was modified succesfully.')
print('')
open('ftikreg.par','w').write('\n'.join(pars))

if test:
    print('Now running ftikreg.exe: ')
    print('')
    subprocess.Popen("wine /home/fernando/Nextcloud/Papers/NMRsoftware/ftikreg_2.00.exe",shell=True)

time_to_wait = 9
time_counter = 0
while not os.path.exists(str(ID)+name+".txt_avg"):
        t.sleep(1)
        time_counter += 1
        if time_counter > time_to_wait:break
print('')
print('Done!')

rightlim = 1.5

try:
    avg     = np.loadtxt(files+'_avg'+'.dat')
    avg     = avg[avg[:,0]<rightlim,:]
except ValueError:
    with open(files+'_avg'+'.dat','r') as file:
        filedata=file.read()
    filedata = filedata.replace('************','0')                         
    with open(files+'_avg'+'.dat','w') as file: 
        file.write(filedata)
    avg     = np.loadtxt(files+'_avg'+'.dat')
    avg     = avg[avg[:,0]<rightlim,:]
try:
    bupc    = np.loadtxt(files+'_bupc'+'.dat')
except:
    with open(files+'_bupc'+'.dat','r') as file:
        filedata=file.read()
    filedata = filedata.replace('************','0')                         
    with open(files+'_bupc'+'.dat','w') as file: 
        file.write(filedata)
    bupc    = np.loadtxt(files+'_bupc'+'.dat')

try:
    chi     = np.loadtxt(files+'_chi'+'.dat')
except:
    with open(files+'_chi'+'.dat','r') as file:
        filedata=file.read()
    filedata = filedata.replace('************','0')                         
    with open(files+'_chi'+'.dat','w') as file: 
        file.write(filedata)
    chi     = np.loadtxt(files+'_chi'+'.dat')

try:
    distrib = np.loadtxt(files+'_distrib'+'.dat')
    distrib = distrib[distrib[:,0]<rightlim,:] #kHz

except:
    with open(files+'_distrib'+'.dat','r') as file:
        filedata=file.read()
    filedata = filedata.replace('************','0')                         
    with open(files+'_distrib'+'.dat','w') as file: 
        file.write(filedata)
    distrib = np.loadtxt(files+'_distrib'+'.dat')
    distrib = distrib[distrib[:,0]<rightlim,:] #kHz

try:
    var     = np.loadtxt(files+'_var'+'.dat')
    var     = var[var[:,0]<rightlim,:]

except:
    with open(files+'_var'+'.dat','r') as file:
        filedata=file.read()
    filedata = filedata.replace('************','0')                         
    with open(files+'_var'+'.dat','w') as file: 
        file.write(filedata)
    var     = np.loadtxt(files+'_var'+'.dat')
    var = var[var[:,0]<rightlim,:]


if test:
    fig6, ax6 = plt.subplots()
    ax6.loglog(chi[:,0],chi[:,1],'ks',label=r'$\chi^2 distributions$')
    vec = np.linspace(1,len(chi[:,0]),num=len(chi[:,0]))
    for i, txt in enumerate(vec):
        ax6.annotate(int(txt), (chi[i,0],chi[i,1]+0.00001))
    plt.ylabel(r'$\chi^2$')
    plt.title('Best fit')
    plt.legend(loc='upper right')
    plt.show()
if test:
    print('')
    print('Which distribution do you want to work with? It is recommended not to take one living in the plateau. ')
    print('')
    chivalue1 = int(input('From '))
    chivalue2 = int(input('To '))
if not test:
    chivalue = 10
chilist = np.arange(chivalue1,chivalue2+1)
for chivalue in chilist:
    avgvalue = avg[len(avg[:,chivalue])-1,chivalue]*1000 #Dres in Hz
    varvalue = var[len(var[:,chivalue])-1,chivalue]*1000 #err in Hz
    relerr   = varvalue/avgvalue #relative error in %

    maxdres = distrib[distrib[:,chivalue].argmax(),0]

    if test:
        fig7 = plt.figure(figsize=(16,9))
        plt.plot(1000*distrib[:,0],distrib[:,chivalue],'k')
        plt.xlim(left=0,right=1000*rightlim)
        plt.ylim(bottom=0)
        plt.xlabel(r'$D_{res} (Hz)$')
        plt.ylabel('Frequency')
        plt.title(r'$D_{res}$'+' best distribution: '+str(chivalue))
        plt.text(0.75*plt.xlim()[1],0.9*plt.ylim()[1],r'$\overline{D_{res}} = %.3f \pm %.3f\,\,(Hz)$' % (avgvalue,varvalue))
        plt.text(0.75*plt.xlim()[1],0.8*plt.ylim()[1],r'$D^*_{res} = %.3f \pm %.3f\,\,(Hz)$' % (maxdres*1000,varvalue))
        plt.text(0.75*plt.xlim()[1],0.7*plt.ylim()[1],r'$\delta = $'+str(np.round(relerr,3)))
        plt.text(0.75*plt.xlim()[1],0.6*plt.ylim()[1],r'$\Phi_{deff} =$'+r'$ %f \pm %f$' % (np.round((A+A1)*100,3),np.round((Aerr+A1err)*100,3)) + ' %')
        plt.show()
chivalue = int(input('Distribution chosen: '))

avgvalue = avg[len(avg[:,chivalue])-1,chivalue]*1000 #Dres in Hz
varvalue = var[len(var[:,chivalue])-1,chivalue]*1000 #err in Hz
relerr   = varvalue/avgvalue #relative error in %

maxdres = distrib[distrib[:,chivalue].argmax(),0]

fig7 = plt.figure(figsize=(16,9))
plt.plot(1000*distrib[:,0],distrib[:,chivalue],'k')
plt.xlim(left=0,right=1000*rightlim)
plt.ylim(bottom=0)
plt.xlabel(r'$D_{res} (Hz)$')
plt.ylabel('Frequency')
plt.title(r'$D_{res}$'+' best distribution: '+str(chivalue))
plt.text(0.75*plt.xlim()[1],0.9*plt.ylim()[1],r'$\overline{D_{res}} = %.3f \pm %.3f\,\,(Hz)$' % (avgvalue,varvalue))
plt.text(0.75*plt.xlim()[1],0.8*plt.ylim()[1],r'$D^*_{res} = %.3f \pm %.3f\,\,(Hz)$' % (maxdres*1000,varvalue))
plt.text(0.75*plt.xlim()[1],0.7*plt.ylim()[1],r'$\delta = $'+str(np.round(relerr,3)))
plt.text(0.75*plt.xlim()[1],0.6*plt.ylim()[1],r'$\Phi_{deff} =$'+r'$ %f \pm %f$' % (np.round((A+A1)*100,3),np.round((Aerr+A1err)*100,3)) + ' %')
plt.show()

np.savetxt('bestdistribution_'+str(ID)+'.dat',np.transpose([1000*distrib[:,0],distrib[:,chivalue]]))

if test:
    fig8 = plt.figure()
    plt.plot(time,InDQ,'ks',label='InDQ')
    plt.plot(time,bupc[:,chivalue],'bo',label='InDQ bupc '+str(chivalue))
    plt.axhline(0.5,c='red')
    plt.xlim(left=0,right=20)
    plt.ylim(bottom=0,top=0.6)
    plt.xlabel('Time (ms)')
    plt.ylabel('InDQ')
    plt.title('Normalized Multiple Quantum NMR intensity signal')
    plt.legend(loc='upper right')
    plt.show()
saving = bool(input('Hit enter if you do not want to save the data. '))
if saving:
    dirdest = path+str(ID)+name
    if not os.path.exists(dirdest):
            os.makedirs(dirdest)
    else:
        raise('You should change the directory name for this analysis')
    print('Files moved.')

    if test:
        shutil.copy(filename,dirdest)
        shutil.move(str(ID)+name+'.txt'+'_avg'+'.dat',dirdest)
        shutil.move(str(ID)+name+'.txt'+'_bupc'+'.dat',dirdest)
        shutil.move(str(ID)+name+'.txt'+'_chi'+'.dat',dirdest)
        shutil.move(str(ID)+name+'.txt'+'_distrib'+'.dat',dirdest)
        shutil.move(str(ID)+name+'.txt'+'_var'+'.dat',dirdest)
        shutil.move('bestdistribution_'+str(ID)+'.dat',dirdest)
    print('Files moved.')

    if test:
        fig1.savefig(dirdest+'/INOTNOR_'+str(ID)+'.pdf')
        fig2.savefig(dirdest+'/INOR_'+str(ID)+'.pdf')
        fig3.savefig(dirdest+'/Isub_'+str(ID)+'.pdf')
        fig4.savefig(dirdest+'/Ireg_'+str(ID)+'.pdf')
        fig5.savefig(dirdest+'/InDQ_'+str(ID)+'.pdf')
        fig6.savefig(dirdest+'/Chisq_'+str(ID)+'.pdf')
        fig7.savefig(dirdest+'/Dist_'+str(ID)+'.pdf')
        fig8.savefig(dirdest+'/InDQtotal_'+str(ID)+'.pdf')
    print('Figures saved.')
else:
    print('Retry.')