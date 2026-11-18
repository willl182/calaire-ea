The uncertainty budget for **nitrogen oxides (\\\\(\\text{NO}\_x\\\\), comprising \\\\(\\text{NO}\\\\) and \\\\(\\text{NO}\_2\\\\)) analyzers** operating on the chemiluminescence principle is governed by **BS EN 14211** and the ISO GUM framework (EN ISO 14956\) 1, 2\.

Because \\\\(\\text{NO}\_2\\\\) is determined indirectly as the difference between total \\\\(\\text{NO}\_x\\\\) and \\\\(\\text{NO}\\\\) (\\\\(\\text{NO}\_2 \= \\frac{\\text{NO}\_x \- \\text{NO}}{E\_c} \\times 100\\\\), where \\\\(E\_c\\\\) is the converter efficiency) 3, the uncertainty budget combines the variances of both measurement channels along with the efficiency of the \\\\(\\text{NO}\_2 \\rightarrow \\text{NO}\\\\) converter 4, 5\.

## **1\. Measurement Model & Governing Equation**

The measurement result \\\\(c\\\\) is modeled as the true concentration \\\\(c^\*\\\\) plus the sum of influence contributions \\\\(c\_k\\\\) 6:

\\\\c \= c^\* \+ \\sum\_{k} c\_k \\tag{1}\\\\

Applying the Law of Propagation of Uncertainty (LPU), random precision components are included twice (in quadrature for both \\\\(\\text{NO}\\\\) and \\\\(\\text{NO}\_x\\\\) channels), systematic bias components are accounted for once, and specific \\\\(\\text{NO}\_2\\\\) converter effects are added 5, 7\.

## **2\. Laboratory Type Approval Uncertainty Budget (BS EN 14211, Annex E.3)**

During laboratory type approval at the hourly limit value (\\\\(l\_h \= 104\\text{ nmol/mol}\\\\) or \\\\(200\\ \\mu\\text{g/m}^3\\\\) for \\\\(\\text{NO}\_2\\\\)) 8, 9, the combined standard uncertainty \\\\(u\_c\\\\) is calculated using **Equation (E.3)** 10:

\\\\u\_{c}=\\sqrt{2{u\_{r,z}}^{2}+{2 u\_{r,lh}}^{2}+{u\_{l,lh}}^{2}+{u\_{gp}}^{2}+{u\_{gt}}^{2}+{u\_{st}}^{2}+{u\_{V}}^{2}+{u\_{H\_{2}O}}^{2}+{u\_{int}}^{2}+{u\_{av}}^{2}+{u\_{\\Delta sc}}^{2}+{u\_{EC}}^{2}+{u\_{cg}}^{2}} \\tag{2}\\\\

### Relative Expanded Uncertainty (\\\\(W\\\\))

The expanded uncertainty \\\\(U\\\\) (at \\\\(95\\%\\\\) confidence with coverage factor \\\\(k=2\\\\)) and relative expanded uncertainty \\\\(W\\\\) are computed as 11, 12:

\\\\U \= 2 \\cdot u\_c \\tag{3}\\\\

\\\\W \= \\frac{U}{l\_h} \\times 100\\% \\tag{4}\\\\

*Regulatory Criterion:* \\\\(W \\le 15\\%\\\\) for fixed monitoring stations 13\.

## **3\. Component-by-Component Evaluation Formulas**

Each standard uncertainty component in the budget is calculated as follows 14:

Component Number,Uncertainty Source,Symbol,Evaluation Formula,Source / Assumption

1,Repeatability at zero,"\\\\(u\_{r,z}\\\\)","\\\\(u\_{r,z} \= \\frac{S\_{r,z}}{\\sqrt{m}}\\\\), with \\\\(m \= \\frac{3600}{2(t\_r \+ t\_f)}\\\\)","\\\\(S\_{r,z}\\\\): std dev at zero; \\\\(m\\\\): independent hourly readings based on rise (\\\\(t\_r\\\\)) and fall (\\\\(t\_f\\\\)) response times 14."

2,Repeatability at limit value (\\\\(l\_h\\\\)),"\\\\(u\_{r,lh}\\\\)","\\\\(u\_{r,lh} \= \\frac{S\_{r,lh}}{\\sqrt{m}}\\\\), where \\\\(S\_{r,lh} \= \\frac{l\_h}{c\_t} S\_{r,ct}\\\\)","\\\\(S\_{r,ct}\\\\): repeatability std dev at test concentration \\\\(c\_t\\\\) 15, 16."

3,Lack of fit (linear regression residual),"\\\\(u\_{l,lh}\\\\)","\\\\(u\_{l,lh} \= \\frac{r\_{max}}{100} \\frac{l\_h}{\\sqrt{3}}\\\\)",\\\\(r\_{max}\\\\): largest relative residual (\\\\(\\%\\\\)) from multi-point calibration 17\. Rectangular distribution (\\\\(\\sqrt{3}\\\\)) 17\.

4,Sample gas pressure variation,\\\\(u\_{gp}\\\\),\\\\(u\_{gp} \= \\frac{l\_h}{c\_t} b\_{gp} \\sqrt{\\frac{(P\_2 \- P\_1)^2}{3}}\\\\),"\\\\(b\_{gp}\\\\): pressure sensitivity (\\\\(\\text{nmol/mol/kPa}\\\\)); \\\\(P\_1, P\_2\\\\): min/max pressure range 18."

5,Sample gas temperature variation,\\\\(u\_{gt}\\\\),"\\\\(u\_{gt} \= \\frac{l\_h}{c\_t} b\_{gt} \\sqrt{\\frac{(T\_{G,2} \- T\_{G,1})^2}{3}}\\\\)","\\\\(b\_{gt}\\\\): sample temp sensitivity (\\\\(\\text{nmol/mol/K}\\\\)) 19, 20."

6,Surrounding room temp variation,\\\\(u\_{st}\\\\),"\\\\(u\_{st} \= \\frac{l\_h}{c\_t} b\_{st} \\sqrt{\\frac{(T\_{S,2} \- T\_{S,1})^2}{3}}\\\\)","\\\\(b\_{st}\\\\): ambient temp sensitivity (\\\\(\\text{nmol/mol/K}\\\\)) 20, 21."

7,Electrical voltage variation,\\\\(u\_V\\\\),\\\\(u\_V \= \\frac{l\_h}{c\_t} b\_V \\sqrt{\\frac{(V\_2 \- V\_1)^2}{3}}\\\\),"\\\\(b\_V\\\\): voltage sensitivity (\\\\(\\text{nmol/mol/V}\\\\)) 21, 22."

8a,Water vapour interference (\\\\(H\_2O\\\\)),\\\\(u\_{H2O}\\\\),"\\\\(u\_{H2O} \= b\_{H2O} \\sqrt{\\frac{C\_{H2O,max}^2 \+ C\_{H2O,max} C\_{H2O,min} \+ C\_{H2O,min}^2}{3}}\\\\)","\\\\(H\_2O\\\\) quenching effect (\\\\(19\\ \\text{mmol/mol}\\\\) test gas) 22, 23."

8b–c,"Other chemical interferents (\\\\(CO\_2, NH\_3\\\\))",\\\\(u\_{int}\\\\),"\\\\(b\_{int} \= \\frac{1}{c\_{int}} \\leftX\_{int,z} \+ (X\_{int,c\_t} \- X\_{int,z}) \\frac{l\_h}{c\_t} \\right\\\\) \\\\(u\_{int} \= b\_{int} \\sqrt{\\frac{c\_{int,max}^2 \+ c\_{int,max} c\_{int,min} \+ c\_{int,min}^2}{3}}\\\\)","Interferent influences at zero (\\\\(X\_{int,z}\\\\)) and span (\\\\(X\_{int,c\_t}\\\\)), summed in positive/negative branches per EN ISO 14956 23, 24."

9,Averaging error,\\\\(u\_{av}\\\\),\\\\(u\_{av} \= \\frac{E\_{av}}{100} \\frac{l\_h}{\\sqrt{3}}\\\\),\\\\(E\_{av}\\\\): averaging error (\\\\(\\%\\\\)) from fluctuating concentrations 25\.

18,Sample vs calibration port difference,\\\\(u\_{\\Delta sc}\\\\),\\\\(u\_{\\Delta sc} \= \\frac{\\Delta X\_{SC}}{100} l\_h\\\\),"\\\\(\\Delta X\_{SC}\\\\): percentage difference between ports (\\\\(\\le 1.0\\%\\\\)) 26, 27."

21,Converter efficiency (\\\\(E\_c\\\\)),\\\\(u\_{EC}\\\\),\\\\(u\_{EC} \= \\left( 1 \- \\frac{E\_c}{100} \\right) l\_h\\\\),Direct contribution for converter efficiency \\\\(E\_c \\ge 98\\%\\\\) 27\.

22,Calibration gas standard,\\\\(u\_{cg}\\\\),\\\\(u\_{cg} \= \\frac{W\_{cg}}{2 \\times 100} l\_h\\\\),"\\\\(W\_{cg}\\\\): expanded uncertainty of \\\\(\\text{NO}\\\\) gas cylinder standard (\\\\(\\le 3\\% \\text{ to } 4\\%\\\\)) 25, 26."

## **4\. Field Operation Uncertainty Budget (BS EN 14211, Annex E.5 & Annex F)**

In field installations, site-specific environmental ranges, **field reproducibility**, **long-term drift**, and **zero gas purity** are incorporated into **Equation (E.29) / (F.1)** 28, 29:

\\\\u\_{c,act} \= \\sqrt{2 u\_{r,z}^2 \+ u\_{r,C}^2 \+ u\_{l,lh}^2 \+ u\_{gp,act}^2 \+ u\_{gt,act}^2 \+ u\_{st,act}^2 \+ u\_{V,act}^2 \+ u\_{H\_2O,act}^2 \+ u\_{int,act}^2 \+ u\_{av}^2 \+ u\_{d,l,z}^2 \+ u\_{d,l,lh}^2 \+ u\_{\\Delta sc}^2 \+ u\_{EC}^2 \+ u\_{zg}^2 \+ u\_{cg}^2} \\tag{5}\\\\

### Additional Field-Specific Components:

1. **Field Reproducibility / Repeatability (\\\\(u\_{r,C}\\\\))**: Replaces \\\\(2 u\_{r,lh}^2\\\\) with \\\\(u\_{r,C} \= \\max(\\sqrt{2} u\_{r,lh}, u\_{r,f})\\\\), where field reproducibility \\\\(u\_{r,f} \= \\frac{S\_{r,f}}{100} l\_h\\\\) 28, 30\.  
2. **Long-Term Zero Drift (\\\\(u\_{d,l,z}\\\\))**: Evaluated over bi-weekly check intervals assuming a rectangular distribution 31:  
3. \\\\u\_{d,l,z} \= \\frac{D\_{l,z}}{\\sqrt{3}} \\tag{6}\\\\  
4. **Long-Term Span Drift (\\\\(u\_{d,l,lh}\\\\))**: Evaluated over periodic calibrations 32:  
5. \\\\u\_{d,l,lh} \= \\frac{D\_{l,span}}{100} \\frac{l\_h}{\\sqrt{3}} \\tag{7}\\\\  
6. **Zero Gas Composition (\\\\(u\_{zg}\\\\))**: Standard uncertainty of zero air purity (\\\\(u\_{zg} \= \\frac{1.0}{\\sqrt{3}} \= 0.58\\text{ nmol/mol}\\\\)) 33\.  
7. **Converter Efficiency Drift Correction (\\\\(u\_{EC,corr}\\\\))**: When converter efficiency drops between \\\\(95\\%\\\\) and \\\\(98\\%\\\\), a numerical correction is applied (\\\\(\\bar{E}\_c\\\\)), and its uncertainty is added 34, 35:  
8. \\\\u\_{EC,corr}^2 \= \\frac{(E\_{c,i} \- E\_{c,i-1})^2}{12} \\quad \\text{or default } u\_{EC} \= 0.02 \\times l\_h \\tag{8}\\\\

## **5\. Worked Example Calculation (BS EN 14211 Table E.5)**

For an hourly limit value \\\\(l\_h \= 104\\text{ nmol/mol}\\\\) (\\\\(200\\ \\mu\\text{g/m}^3\\ \\text{NO}\_2\\\\)) 36:

Parameter / Source,Tested Value,Standard Uncertainty \\\\(u\_i\\\\) (\\\\(\\text{nmol/mol}\\\\)),Variance \\\\(u\_i^2\\\\) (\\\\(\\text{nmol/mol}^2\\\\))

"Repeatability at zero (\\\\(u\_{r,z}\\\\))",\\\\(0.30\\text{ nmol/mol}\\\\),\\\\(0.09\\\\),\\\\(0.008\\\\)

"Lack-of-fit (\\\\(u\_{l,lh}\\\\))",\\\\(1.50\\%\\\\),\\\\(0.90\\\\),\\\\(0.810\\\\)

Sample gas pressure (\\\\(u\_{gp}\\\\)),\\\\(0.10\\text{ nmol/mol/kPa}\\\\),\\\\(0.26\\\\),\\\\(0.068\\\\)

Sample gas temperature (\\\\(u\_{gt}\\\\)),\\\\(0.10\\text{ nmol/mol/K}\\\\),\\\\(0.26\\\\),\\\\(0.068\\\\)

Surrounding temperature (\\\\(u\_{st}\\\\)),\\\\(0.25\\text{ nmol/mol/K}\\\\),\\\\(0.64\\\\),\\\\(0.410\\\\)

Electrical voltage (\\\\(u\_V\\\\)),\\\\(0.012\\text{ nmol/mol/V}\\\\),\\\\(0.03\\\\),\\\\(0.001\\\\)

"Interferents (\\\\(H\_2O, CO\_2, NH\_3\\\\))",Various,\\\\(0.42\\\\),\\\\(0.150\\\\)

Averaging effect (\\\\(u\_{av}\\\\)),\\\\(4.50\\%\\\\),\\\\(2.70\\\\),\\\\(7.290\\\\)

"Field reproducibility (\\\\(u\_{r,f}\\\\))",\\\\(3.10\\%\\\\),\\\\(3.22\\\\),\\\\(10.368\\\\)

"Long-term zero drift (\\\\(u\_{d,l,z}\\\\))",\\\\(1.00\\text{ nmol/mol}\\\\),\\\\(0.58\\\\),\\\\(0.333\\\\)

"Long-term span drift (\\\\(u\_{d,l,lh}\\\\))",\\\\(2.40\\%\\\\),\\\\(1.44\\\\),\\\\(2.074\\\\)

Sample/calibration port diff (\\\\(u\_{\\Delta sc}\\\\)),\\\\(1.00\\%\\\\),\\\\(1.04\\\\),\\\\(1.082\\\\)

Converter efficiency (\\\\(u\_{EC}\\\\)),\\\\(99.0\\%\\\\) (\\\\(E\_c\\\\)),\\\\(2.08\\\\),\\\\(4.326\\\\)

Calibration gas (\\\\(u\_{cg}\\\\)),\\\\(4.00\\%\\\\) (\\\\(W\_{cg}\\\\)),\\\\(2.08\\\\),\\\\(4.326\\\\)

Zero gas purity (\\\\(u\_{zg}\\\\)),\\\\(0.60\\text{ nmol/mol}\\\\),\\\\(0.60\\\\),\\\\(0.360\\\\)

Sum of Variances (\\\\(\\sum u\_i^2\\\\)),—,—,\\\\(31.4\\text{ nmol/mol}^2\\\\)

"Combined Standard Uncertainty (\\\\(u\_{c,act}\\\\))",—,\\\\(5.6\\text{ nmol/mol}\\\\),—

"Relative Expanded Uncertainty (\\\\(W\\\\), \\\\(k=2\\\\))",—,\\\\(10.8\\%\\\\),"(\\\\(\\le 15\\%\\\\) Pass) 36, 37"

📊 Would you like me to generate a tailored report or spreadsheet model to automatically compute this field uncertainty budget for your specific site conditions?

