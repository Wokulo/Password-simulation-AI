# AI-Driven Simulation Framework for Evaluating Password Strength

## Final Submission-Ready Project Report

### Submitted By
- Tobby Vincent Otieno (I132/G/4546/22)
- Willis Otieno (I132/P/2485/21)

### Submitted To
School of Informatics and Innovative Systems, Jaramogi Oginga Odinga University of Science and Technology

### Date
March 2026

## Declaration
We declare that this project report is our original work and has not been submitted to any other institution for academic award.

## Approval
This report is submitted with the approval of the university supervisor.

## Abstract
Passwords continue to be widely used for authentication despite known weaknesses in user password behavior. Many existing password strength meters rely on static rules that do not reflect realistic attack methods. This study presents an AI-driven simulation framework for evaluating password strength by combining machine learning-based classification with attack simulation. The framework extracts key password features, predicts strength categories, and estimates vulnerability under brute-force, dictionary, and hybrid attack scenarios. The project applies an experimental and simulation-based methodology with a web-based prototype for practical testing. The expected contribution is improved realism and accuracy in password risk assessment, helping users and organizations enforce better password practices.

## Table of Contents
- Chapter One: Introduction
- Chapter Two: Literature Review
- Chapter Three: Methodology
- Chapter Four: System Analysis and Requirements
- Chapter Five: System Design
- Chapter Six: System Implementation
- Chapter Seven: Testing and Validation
- Chapter Eight: Results Discussion
- Chapter Nine: Conclusion and Recommendations
- References
- Appendices

## Chapter One: Introduction
### 1.1 Background of the Study
Passwords are one of the most common authentication mechanisms due to low deployment cost and ease of use. However, users often select weak, short, or predictable passwords. Attackers exploit this with brute-force, dictionary, and hybrid techniques. As a result, weak password choice remains a major cybersecurity risk.

### 1.2 Problem Statement
Most password strength evaluation tools use fixed complexity rules that may not represent real attack conditions. Consequently, some vulnerable passwords are incorrectly perceived as secure.

### 1.3 Objectives
#### 1.3.1 General Objective
Design and implement an AI-driven simulation framework for evaluating password strength.

#### 1.3.2 Specific Objectives
1. Build and preprocess a password dataset.
2. Extract meaningful password features.
3. Develop a model to classify password strength.
4. Simulate practical attack techniques.
5. Provide user-friendly risk feedback through a web interface.

### 1.4 Research Questions
1. Can machine learning improve password strength prediction over rule-based methods?
2. How much realism is added by attack simulation?
3. What features most influence accurate strength classification?

### 1.5 Significance of the Study
This study helps users choose stronger passwords, supports institutional password policy enforcement, and contributes to AI-cybersecurity research.

### 1.6 Scope of the Study
The project focuses on supervised classification and controlled simulation of password attacks. It excludes unauthorized live cracking and avoids storing plaintext user passwords.

## Chapter Two: Literature Review
### 2.1 Password Authentication Systems
Password-based authentication remains dominant across web and enterprise systems. Usability and convenience drive continued adoption.

### 2.2 Password Attack Techniques
1. Brute force: tries all possible combinations.
2. Dictionary attacks: uses common wordlists.
3. Hybrid attacks: mutates dictionary terms with symbols, numbers, and case changes.

### 2.3 Machine Learning in Cybersecurity
Machine learning supports pattern-based threat detection and predictive analysis. In password security, models learn structural patterns linked to vulnerable credentials.

### 2.4 Existing Password Strength Tools
Rule-based meters typically evaluate character variety and length but rarely test resistance to realistic cracking strategies.

### 2.5 Research Gap
Few systems unify predictive machine learning and practical attack simulation into one user-facing evaluation framework.

## Chapter Three: Methodology
### 3.1 Research Design
An experimental and simulation-based approach was used to design, implement, and evaluate the framework.

### 3.2 Development Method
Agile methodology enabled iterative progress through requirements gathering, design, implementation, testing, and refinement.

### 3.3 Tools and Technologies
1. Python
2. Flask
3. Custom feature extraction and classifier modules
4. Password dictionary files for simulation

### 3.4 Data Preparation
Password samples were cleaned and transformed. Labels were assigned using strength heuristics and structure-based scoring.

### 3.5 Feature Engineering
Features included length, uppercase/lowercase counts, digit count, symbol count, entropy estimate, sequence detection, and repeated chunk patterns.

### 3.6 Model Development
A lightweight prototype classifier was trained and evaluated. The architecture supports future replacement with advanced models such as Random Forest and XGBoost.

### 3.7 Simulation Design
Attack simulation included:
1. Brute-force attempt estimation.
2. Dictionary word matching.
3. Hybrid mutation matching.

## Chapter Four: System Analysis and Requirements
### 4.1 Functional Requirements
1. Accept password input.
2. Extract password features.
3. Predict strength class.
4. Simulate attack risk.
5. Display evaluation report.

### 4.2 Non-Functional Requirements
1. Security and privacy.
2. Fast response time.
3. Reliability.
4. Ease of use.

### 4.3 Feasibility Study
1. Technical feasibility: tools are accessible and open-source.
2. Economic feasibility: minimal cost.
3. Operational feasibility: easy to deploy and use in controlled environments.

## Chapter Five: System Design
### 5.1 Architecture
The framework uses a three-tier architecture:
1. Presentation layer (web UI).
2. Processing layer (extractor, classifier, simulator).
3. Data layer (model file and dictionary data).

### 5.2 Process Flow
1. User enters password.
2. Features are extracted.
3. Strength is predicted.
4. Attack simulation is executed.
5. Final risk summary is displayed.

### 5.3 Data Design
The system stores model parameters and non-sensitive dictionary resources. It avoids storing plaintext passwords.

## Chapter Six: System Implementation
### 6.1 Modules Implemented
1. Feature extraction module.
2. Classification model module.
3. Attack simulation module.
4. Flask-based web interface.
5. Training script and sample dataset.

### 6.2 User Interface
A simple form accepts password input and returns:
1. Predicted strength label.
2. Risk level.
3. Estimated crack-time bucket.
4. Dictionary/hybrid match indicators.

### 6.3 Security Considerations
1. No plaintext password persistence.
2. Controlled laboratory use only.
3. Input handling designed for safe processing.

## Chapter Seven: Testing and Validation
### 7.1 Unit Testing
Each module was tested independently for expected input/output behavior.

### 7.2 Integration Testing
The full pipeline from input to report was tested successfully.

### 7.3 Performance Testing
The system was assessed for practical response speed in local execution.

### 7.4 Accuracy Testing
Prototype model produced valid classification outputs and demonstrates feasibility for further model enhancement.

## Chapter Eight: Results Discussion
### 8.1 Observed Outcomes
The prototype provides end-to-end evaluation, combining prediction and simulation in one interface.

### 8.2 Practical Value
Users receive risk-focused feedback rather than complexity-only scoring, improving password decision-making.

### 8.3 Limitations
1. Limited dataset scale in prototype stage.
2. Simplified assumptions in attack-time estimation.
3. Need for broader benchmark comparison.

## Chapter Nine: Conclusion and Recommendations
### 9.1 Conclusion
The project demonstrates that integrating AI-driven prediction with password attack simulation yields a more practical and realistic password strength assessment framework than static rule-based approaches.

### 9.2 Recommendations
1. Expand to larger, diverse datasets.
2. Compare multiple advanced machine learning models.
3. Add explainability for model decisions.
4. Integrate into institutional authentication workflows.

### 9.3 Future Work
1. Real-time API integration during user registration.
2. Policy-aware evaluation per organization type.
3. Continuous model retraining against new password trends.

## References
- Include institutional citation style references for password security, machine learning, and cybersecurity evaluation literature.

## Appendices
### Appendix A: Demo Steps
1. Train model.
2. Start Flask app.
3. Test weak and strong passwords.

### Appendix B: Sample Test Passwords
- `password123`
- `admin123`
- `C0mp!exKey2026`
- `Nairobi#2026`
