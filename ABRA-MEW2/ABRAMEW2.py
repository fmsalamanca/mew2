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
print('-------------------- Abragam-like *M*ultiple Quantum-NMR analyzer for *E*lastomeric net*W*orks v*2* (ABRA-MEW2) --------------------')
print('')
print('                                          BY FERNANDO MARTÍN SALAMANCA                                            ')
print('------------------------------------------------------------------------------------------------------------------')
print('------------------------------------------------ ABRA-MEW2 STARTED ----------------------------------------------------')

def deffects2(x,A,tau,b,A1,tau1,b1):
    return A*np.exp(-np.power(x/tau,b))+A1*np.exp(-np.power(x/tau1,b1))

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
print('3. Double free exponential fit '+r'(A1*exp(-t/tau1)^b+A2*exp(-t/tau2)^b)')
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
if test:
    primetime  = float(input('Choose the minimum time where the regression will take place. Time = '))
    primetime2 = input('Choose the last point where the regression will take place. If Enter is hit, the last data point is chosen. Time = ')
    if primetime2 == '':
        primetime2 = max(time)

if not test:
    primetime = 5
primetime2=float(primetime2)

if model=='db':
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
        plt.plot(time[(time>primetime) & (time<primetime2)],deffects2(time[(time>primetime) & (time<primetime2)],A,tau,b,A1,tau1,b1),'r',label='Model')
    elif model=='sng':
        plt.plot(time[(time>primetime) & (time<primetime2)],deffects(time[(time>primetime) & (time<primetime2)],A,tau,b),'r',label='Model')
    elif model=='exp':
        plt.plot(time[(time>primetime) & (time<primetime2)],deffectsexp(time[(time>primetime) & (time<primetime2)],A,tau),'r',label='Model')
    #plt.xlim(right=60)
    plt.xlabel(r'$\tau_{DQ}$'+' (ms)')
    plt.ylabel(r'$I_{ref}-I_{DQ}$')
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
        plt.text(0.65*plt.xlim()[1],0.4*plt.ylim()[1],r"$b = %.1f \pm %.1f$" % (1,0),{'fontsize': 15})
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
#print('Cut point for Fast Tikhonov regularization: %f' % cutpoint[0])
#print('Covariance: %f' % (1-np.linalg.det(covar)))
if not test:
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

def abragam(tau,Dres):
    part1 = np.exp(-(0.378*2*np.pi*Dres*tau)**1.5)
    part2 = np.cos(0.583*2*np.pi*Dres*tau)
    return 0.5*(1-part1*part2)

def gauss(tau,Dres):
    return 0.5*(1-np.exp(-0.4*4*np.pi**2*Dres**2*tau**2))

paramsAL, covarAL = curve_fit(abragam,time,InDQ)

DresAL = paramsAL[0]*1000
DresALerr = covarAL[0,0]*1000

paramsG, covarG = curve_fit(gauss,time,InDQ)

DresG = paramsG[0]*1000
DresGerr = covarG[0,0]*1000

if test:
    fig8 = plt.figure()
    plt.plot(time,InDQ,'ks',label=r'$I_{nDQ}$')
    plt.plot(time,abragam(time,paramsAL[0]),'b',label=r'$I_{nDQ}$'+r' from Abragam-like function with $D_{res}$ = '+str(np.round(DresAL,2))+' +- '+str(np.round(DresALerr,2))+' (Hz)')
    plt.plot(time,gauss(time,paramsG[0]),'g',label=r'$I_{nDQ}$'+r' from gaussian function with $D_{res}$ = '+str(np.round(DresG,2))+' +- '+str(np.round(DresGerr,2))+' (Hz)')

    plt.axhline(0.5,c='red')
    plt.xlim(left=0,right=20)
    plt.ylim(bottom=0,top=0.6)
    plt.xlabel(r'$\tau_{DQ}$'+' (ms)')
    plt.ylabel(r'$I_{nDQ}$')
    plt.title('Normalized Multiple Quantum NMR intensity signal')
    plt.legend(loc='lower right')
    plt.show()



filename = filename[:-4]
saving = input('Save? (y)es / (n)o: ')

if str(saving) == 'n':
    print('Not saved.')

if str(saving) == 'y':
    dirdest = filename
    print(os.path.exists(dirdest))
    if not os.path.exists(dirdest):
            os.makedirs(dirdest)
    else:
        raise ValueError
    

    if test:
        np.savetxt(dirdest+'/Iref-'+filename+'.dat',np.transpose([time,Iref]))
        np.savetxt(dirdest+'/IDQ-'+filename+'.dat',np.transpose([time,IDQ]))
        np.savetxt(dirdest+'/InDQ-'+filename+'.dat',np.transpose([time,InDQ]))
        if model=='db':
            Itail = deffects2(time,A,tau,b,A1,tau1,b1)
        elif model=='sng':
            Itail = deffects(time,A,tau,b)
        elif model=='exp':
            Itail = deffectsexp(time,A,tau)
        np.savetxt(dirdest+'/Itail-'+filename+'.dat',np.transpose([time,Itail]))
        os.system('copy '+filename+' '+dirdest+'\\'+filename)
    print('Files moved.')

    if test:
        fig1.savefig(dirdest+'/INOTNOR_'+filename+'.png')
        fig2.savefig(dirdest+'/INOR_'+filename+'.png')
        fig3.savefig(dirdest+'/Isub_'+filename+'.png')
        fig4.savefig(dirdest+'/Ireg_'+filename+'.png')
        #fig5.savefig(dirdest+'/InDQ_'+filename+'.png')
        fig8.savefig(dirdest+'/InDQtotal_'+filename+'.png')
    print('Figures saved.')
else:
    print('Retry.')