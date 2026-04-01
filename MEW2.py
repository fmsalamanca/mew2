import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
import os
import os.path
import shutil
import subprocess
import matplotlib.pylab as pylab

params = {'legend.fontsize': 'xx-large',
            'figure.figsize': (16,9),
            'axes.labelsize': 'xx-large',
            'axes.titlesize': 'xx-large',
            'xtick.labelsize': 'xx-large',
            'ytick.labelsize': 'xx-large'}
plt.rc('figure',figsize=(16,9))
pylab.rcParams.update(params)

print('------------------------------------------------------------------------------------------------------------------')
print('-------------------- *M*ultiple Quantum-NMR analyzer for *E*lastomeric net*W*orks v*2* (MEW2) --------------------')
print('')
print('                                          BY FERNANDO MARTÍN SALAMANCA                                            ')
print('------------------------------------------------------------------------------------------------------------------')
print('------------------------------------------------ MEW2 STARTED ----------------------------------------------------')

def deffects2(x,A,tau,A1,tau1):
    return A*np.exp(-x/tau)+A1*np.exp(-x/tau1)

def deffects(x,A,tau,b):
     return A*np.exp(-np.power(x/tau,b))  

def deffectsexp(x,A,tau):
     return A*np.exp(-x/tau) 

for files in os.listdir(os.getcwd()):
    if files.endswith('.txt'):
        data = np.loadtxt(files)
        filename = files

time = data[:,0]
Iref = data[:,1]
IDQ  = data[:,2]
del data

test = True

if test:
    fig1 = plt.figure()
    plt.plot(time,Iref,'ks',label=r'$I_{ref}$')
    plt.plot(time,IDQ,'rs',label=r'$I_{DQ}$')
    plt.xlim(left=0)
    plt.ylim(bottom=0)
    plt.xlabel(r'$\tau_{DQ}$'+' (ms)')
    plt.ylabel('I (a.u.)')
    plt.title('NMR intensity signal')
    plt.legend()
    plt.show()
print('')
print('Showing raw intensities.')
IDQ  = IDQ/Iref[0]
Iref = Iref/Iref[0]

if test:
    fig2 = plt.figure(figsize=(16,9))
    plt.plot(time,Iref,'ks',label=r'$I_{ref}$')
    plt.plot(time,IDQ,'rs',label=r'$I_{DQ}$')
    plt.xlim(left=0)
    plt.ylim(bottom=0)
    plt.xlabel(r'$\tau_{DQ}$'+' (ms)')
    plt.ylabel('I (a.u.)')
    plt.title('Re-scaled NMR intensity signal')
    plt.legend()
    plt.show()
print('')
print('Showing re-scaled intensities.')
IsumDQ = Iref + IDQ
IsubDQ = Iref - IDQ

if test:
    fig3 = plt.figure()
    ax = fig3.add_subplot(1,1,1)
    ax.set_yscale('log')
    plt.plot(time,IsubDQ,'ks',label=r'$I_{ref}-I_{DQ}$')
    plt.xlim(left=0)
    plt.ylim(top=1)
    plt.xlabel(r'$\tau_{DQ}$'+' (ms)')
    plt.ylabel(r'$I_{ref}-I_{DQ}$' )
    plt.title('Normalized '+r'$I_{ref} - I_{DQ}$'+' NMR intensity signal')
    plt.legend()
    plt.show()
print('')
print('Showing non-coupled fraction of defects.')
print('')
print('Choosing best fitting mathematical model: ')
print('1. Simple exponential fit '+r'(A*exp(-t/tau))')
print('2. Free exponential fit '+r'(A*exp(-t/tau)^b)')
print('3. Double exponential fit '+r'(A1*exp(-t/tau1)+A2*exp(-t/tau2))')
print('')
if test:
    model = str(input('Choose 1, 2 or 3. '))
    if model == '' or model == '1':
        model = 'exp'
    elif model == '2':
        model = 'sng'
    elif model == '3':
        model = 'db'
    else:
        raise ValueError

if not test:
    model = 'exp'
print('')
if True:
    primetime  = float(input('Choose the minimum time where the regression will take place. Time = '))
    primetime2 = input('Choose the maximum time where the regression will take place. If Enter is hit, full span range is selected. Time = ')
    if primetime2 == '':
        primetime2 = max(time)
'''
if model == 'db':
    primetime1  = float(input('Choose the minimum time where the 1st regression will take place. Time = '))
    primetime2 = float(input('Choose the last point where the 1st regression will take place. Time = '))
    primetime3  = float(input('Choose the minimum time where the 2nd regression will take place. Time = '))
    primetime4 = input('Choose the last point where the 2nd regression will take place. If Enter is hit, the last data point is chosen. Time = ')
    if primetime4 == '':
        primetime4 = float(max(time))
'''
if not test:
    primetime = 5
primetime2=float(primetime2)

if model=='db':
    params, covar = curve_fit(deffects2, time[(time>primetime) & (time<primetime2)], IsubDQ[(time>primetime) & (time<primetime2)])
    
    A       = params[0]
    tau     = params[1]
    b       = 1
    Aerr    = covar[0,0]
    tauerr  = covar[1,1]
    berr    = 0

    A1      = params[2]
    tau1    = params[3]
    b1      = 1
    A1err   = covar[2,2]
    tau1err = covar[3,3]
    b1err   = 0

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
else:
    raise ValueError

if test:
    fig4 = plt.figure()
    ax = fig4.add_subplot(1,1,1)
    ax.set_yscale('log')
    plt.plot(time,IsubDQ,'ks',label=r'$I_{ref}-I_{DQ}$')
    if model=='db':
        plt.plot(time[(time>primetime) & (time<primetime2)],deffects2(time[(time>primetime) & (time<primetime2)],A,tau,A1,tau1),'r',label='Model')
    elif model=='sng':
        plt.plot(time[(time>primetime) & (time<primetime2)],deffects(time[(time>primetime) & (time<primetime2)],A,tau,b),'r',label='Model')
    elif model=='exp':
        plt.plot(time[(time>primetime) & (time<primetime2)],deffectsexp(time[(time>primetime) & (time<primetime2)],A,tau),'r',label='Model')
    #plt.xlim(right=60)
    plt.xlabel(r'$\tau_{DQ}$'+' (ms)')
    plt.ylabel(r'$I_{ref}-I_{DQ}$')
    plt.title('Normalized defects NMR intensity signal')
    if model=='db':
        plt.text(0.65*plt.xlim()[1],0.85*plt.ylim()[1],r"$A1 = %f \pm %f $" % (A,Aerr),{'fontsize': 15})
        plt.text(0.65*plt.xlim()[1],0.7*plt.ylim()[1],r"$A2 = %f \pm %f $" % (A1,A1err),{'fontsize': 15})
        plt.text(0.65*plt.xlim()[1],0.55*plt.ylim()[1],r"$\tau_1 = %f \pm %f$" % (tau,tauerr),{'fontsize': 15})
        plt.text(0.65*plt.xlim()[1],0.4*plt.ylim()[1],r"$\tau_2 = %f \pm %f$" % (tau1,tau1err),{'fontsize': 15})
        plt.text(0.55*plt.xlim()[1],0.25*plt.ylim()[1],r"$I_{def} = A_1\cdot e^{-\left(\frac{t}{\tau_1}\right)} + A_2\cdot e^{-\left(\frac{t}{\tau_2}\right)}$",{'fontsize': 25})
    elif model=='sng':
        plt.text(0.65*plt.xlim()[1],0.7*plt.ylim()[1],r"$A = %f \pm %f$" % (A,Aerr),{'fontsize': 15})
        plt.text(0.65*plt.xlim()[1],0.55*plt.ylim()[1],r"$\tau = %f \pm %f$" % (tau,tauerr),{'fontsize': 15})
        plt.text(0.65*plt.xlim()[1],0.4*plt.ylim()[1],r"$b = %f \pm %f$" % (b,berr),{'fontsize': 15})
        plt.text(0.65*plt.xlim()[1],0.25*plt.ylim()[1],r'$I_{def} = A\cdot e^{-\left(\frac{t}{\tau}\right)^b}$',{'fontsize': 25})
    elif model=='exp':
        plt.text(0.65*plt.xlim()[1],0.7*plt.ylim()[1],r"$A = %f \pm %f$" % (A,Aerr),{'fontsize': 15})
        plt.text(0.65*plt.xlim()[1],0.55*plt.ylim()[1],r"$\tau = %f \pm %f$" % (tau,tauerr),{'fontsize': 15})
        plt.text(0.65*plt.xlim()[1],0.4*plt.ylim()[1],r"$b = %.1f \pm %.1f$" % (1,0),{'fontsize': 15})
        plt.text(0.65*plt.xlim()[1],0.25*plt.ylim()[1],r'$I_{def} = A\cdot e^{-\left(\frac{t}{\tau}\right)^b}$',{'fontsize': 25})
    plt.legend()
plt.show()

if model=='db':
    IsDQ = IsumDQ - deffects2(time,A,tau,A1,tau1)
elif model=='sng':
    IsDQ = IsumDQ - deffects(time,A,tau,b)
elif model=='exp':
    IsDQ = IsumDQ - deffectsexp(time,A,tau)
InDQ = IDQ/IsDQ

maxindex = np.where(InDQ == max(InDQ[(time<10) & (InDQ<0.6) & (InDQ>0)]))[0]
cutpoint = InDQ[maxindex-1]
cutpoint = [0.5]
#cutpoint = [InDQ[42]]
#print('Cut point for Fast Tikhonov regularization: %f' % cutpoint[0])
#print('Covariance: %f' % (1-np.linalg.det(covar)))
if test:
    fig5 = plt.figure(figsize=(16,9))
    plt.plot(time,InDQ,'ks',label=r'$I_{nDQ}$')
    plt.axhline(0.5,c='red')
    plt.xlim(left=0,right=20)
    plt.ylim(bottom=0,top=0.6)
    plt.xlabel(r'$\tau_{DQ}$'+' (ms)')
    plt.ylabel(r'$I_{nDQ}$')
    plt.title('Normalized Multiple Quantum NMR intensity signal')
    plt.legend(loc='upper right')
    plt.show()

np.savetxt('ftikreg.dat',np.transpose([time,InDQ]))
print('')
print('New ftikreg.dat file was created succesfully.')
print('')

filename = filename[:-4]

pars = open('ftikreg.par').read().splitlines()
pars[0] = filename + '     FILENAME'
print('ftikreg.par FILENAME was modified succesfully.')
print('')

pars[6] = str(cutpoint[0]) + '       CUT  (0.45 is recommended for Gauss Kernel) '
print('ftikreg.par CUTPOINT was modified succesfully.')
print('')
open('ftikreg.par','w').write('\n'.join(pars))

if test:
    print('Now running ftikreg.exe: ')
    print('')
    #os.startfile('ftikreg_2.00.exe', 'print')
    subprocess.check_output('start ftikreg_2.00.exe', shell=True)
print('Done!')

rightlim = 1.5

try:
    avg     = np.loadtxt(filename+'_avg'+'.dat')
    avg     = avg[avg[:,0]<rightlim,:]
except ValueError:
    with open(filename+'_avg'+'.dat','r') as file:
        filedata=file.read()
    filedata = filedata.replace('************','0')                         
    with open(filename+'_avg'+'.dat','w') as file: 
        file.write(filedata)
    avg     = np.loadtxt(filename+'_avg'+'.dat')
    avg     = avg[avg[:,0]<rightlim,:]
try:
    bupc    = np.loadtxt(filename+'_bupc'+'.dat')
except:
    with open(filename+'_bupc'+'.dat','r') as file:
        filedata=file.read()
    filedata = filedata.replace('************','0')                         
    with open(filename+'_bupc'+'.dat','w') as file: 
        file.write(filedata)
    bupc    = np.loadtxt(filename+'_bupc'+'.dat')

try:
    chi     = np.loadtxt(filename+'_chi'+'.dat')
except:
    with open(filename+'_chi'+'.dat','r') as file:
        filedata=file.read()
    filedata = filedata.replace('************','0')                         
    with open(filename+'_chi'+'.dat','w') as file: 
        file.write(filedata)
    chi     = np.loadtxt(filename+'_chi'+'.dat')

try:
    distrib = np.loadtxt(filename+'_distrib'+'.dat')
    distrib = distrib[distrib[:,0]<rightlim,:] #kHz

except:
    with open(filename+'_distrib'+'.dat','r') as file:
        filedata=file.read()
    filedata = filedata.replace('************','0')                         
    with open(filename+'_distrib'+'.dat','w') as file: 
        file.write(filedata)
    distrib = np.loadtxt(filename+'_distrib'+'.dat')
    distrib = distrib[distrib[:,0]<rightlim,:] #kHz

try:
    var     = np.loadtxt(filename+'_var'+'.dat')
    var     = var[var[:,0]<rightlim,:]

except:
    with open(filename+'_var'+'.dat','r') as file:
        filedata=file.read()
    filedata = filedata.replace('************','0')                         
    with open(filename+'_var'+'.dat','w') as file: 
        file.write(filedata)
    var     = np.loadtxt(filename+'_var'+'.dat')
    var = var[var[:,0]<rightlim,:]


if test:
    fig6, ax6 = plt.subplots()
    ax6.loglog(chi[:,0],chi[:,1],'ks',label=r'$\chi^2$'+' distributions')
    vec = np.linspace(1,len(chi[:,0]),num=len(chi[:,0]))
    for i, txt in enumerate(vec):
        ax6.annotate(int(txt), (chi[i,0],chi[i,1]+0.00001))
    plt.ylabel(r'$\chi^2$')
    plt.title(r'$\chi^2$'+' distributions')
    plt.legend(loc='upper right')
    plt.show()
if test:
    print('')
    print('Which distribution do you want to work with? It is recommended not to take one living in the plateau. ')
    print('')
    print('Checking Dres distributions')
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
        plt.xlabel(r'$D_{res}$'+' (Hz)')
        plt.ylabel('Amplitude (a.u.)')
        plt.title(r'$D_{res}$'+' best distribution: '+str(chivalue))
        plt.text(0.75*plt.xlim()[1],0.9*plt.ylim()[1],r'$\overline{D_{res}} = %.3f \pm %.3f\,\,(Hz)$' % (avgvalue,varvalue))
        plt.text(0.75*plt.xlim()[1],0.8*plt.ylim()[1],r'$D^*_{res} = %.3f \pm %.3f\,\,(Hz)$' % (maxdres*1000,varvalue))
        plt.text(0.75*plt.xlim()[1],0.7*plt.ylim()[1],r'$\delta = $'+str(np.round(relerr,3)))
        plt.text(0.75*plt.xlim()[1],0.6*plt.ylim()[1],r'$\Phi_{def} =$'+r'$ %.3f \pm %.3f$' % (np.round((A+A1)*100,3),np.round((Aerr+A1err)*100,3)) + ' %')
        plt.show()
chivalue = int(input('Number of distribution chosen: '))

avgvalue = avg[len(avg[:,chivalue])-1,chivalue]*1000 #Dres in Hz
varvalue = var[len(var[:,chivalue])-1,chivalue]*1000 #err in Hz
relerr   = varvalue/avgvalue #relative error in %

maxdres = distrib[distrib[:,chivalue].argmax(),0]

fig7 = plt.figure(figsize=(16,9))
plt.plot(1000*distrib[:,0],distrib[:,chivalue],'k')
plt.xlim(left=0,right=1000*rightlim)
plt.ylim(bottom=0)
plt.xlabel(r'$D_{res}$'+' (Hz)')
plt.ylabel('Amplitude (a.u.)')
plt.title(r'$D_{res}$'+' best distribution: '+str(chivalue))
plt.text(0.75*plt.xlim()[1],0.9*plt.ylim()[1],r'$\overline{D_{res}} = %.3f \pm %.3f\,\,(Hz)$' % (avgvalue,varvalue))
plt.text(0.75*plt.xlim()[1],0.8*plt.ylim()[1],r'$D^*_{res} = %.3f \pm %.3f\,\,(Hz)$' % (maxdres*1000,varvalue))
plt.text(0.75*plt.xlim()[1],0.7*plt.ylim()[1],r'$\delta = $'+str(np.round(relerr,3)))
plt.text(0.75*plt.xlim()[1],0.6*plt.ylim()[1],r'$\Phi_{def} =$'+r'$ %.3f \pm %.3f$' % (np.round((A+A1)*100,3),np.round((Aerr+A1err)*100,3)) + ' %')
plt.show()

np.savetxt('bestdistribution_'+filename+'.dat',np.transpose([1000*distrib[:,0],distrib[:,chivalue]]))
np.savetxt('bestindq_'+filename+'.dat',np.transpose([time,InDQ]))



if test:
    fig8 = plt.figure()
    plt.plot(time,InDQ,'ks',label=r'$I_{nDQ}$')
    plt.plot(time,bupc[:,chivalue],'bo',label=r'$I_{nDQ}$'+' from ftikreg_2.00 '+str(chivalue))
    plt.axhline(0.5,c='red')
    plt.xlim(left=0,right=20)
    plt.ylim(bottom=0,top=0.6)
    plt.xlabel(r'$\tau_{DQ}$'+' (ms)')
    plt.ylabel(r'$I_{nDQ}$')
    plt.title('Normalized Multiple Quantum NMR intensity signal')
    plt.legend(loc='upper right')
    plt.show()
saving = input('Save? (y)es / (n)o: ')

if str(saving) == 'n':
    os.remove(filename+'_avg'+'.dat')
    os.remove(filename+'_bupc'+'.dat')
    os.remove(filename+'_chi'+'.dat')
    os.remove(filename+'_distrib'+'.dat')
    os.remove(filename+'_var'+'.dat')
    os.remove('bestdistribution_'+filename+'.dat')
    os.remove('bestindq_'+filename+'.dat')

if str(saving) == 'y':
    dirdest = filename
    if not os.path.exists(dirdest):
            os.makedirs(dirdest)
    else:
        raise ValueError
    if test:
        
        shutil.move(filename+'_avg'+'.dat',dirdest)
        shutil.move(filename+'_bupc'+'.dat',dirdest)
        shutil.move(filename+'_chi'+'.dat',dirdest)
        shutil.move(filename+'_distrib'+'.dat',dirdest)
        shutil.move(filename+'_var'+'.dat',dirdest)
        shutil.move('bestdistribution_'+filename+'.dat',dirdest)
        shutil.move('bestindq_'+filename+'.dat',dirdest)

        
        os.system('copy '+filename+'.txt'+' '+dirdest+'\\'+filename+'.txt')
    print('Files moved.')

    if test:
        fig1.savefig(dirdest+'/INOTNOR_'+filename+'.png')
        fig2.savefig(dirdest+'/INOR_'+filename+'.png')
        fig3.savefig(dirdest+'/Isub_'+filename+'.png')
        fig4.savefig(dirdest+'/Ireg_'+filename+'.png')
        fig5.savefig(dirdest+'/InDQ_'+filename+'.png')
        fig6.savefig(dirdest+'/Chisq_'+filename+'.png')
        fig7.savefig(dirdest+'/Dist_'+filename+'.png')
        fig8.savefig(dirdest+'/InDQtotal_'+filename+'.png')
    print('Figures saved.')
else:
    print('Retry.')