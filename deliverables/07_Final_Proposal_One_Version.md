 # Final Project Proposal

## Title
AI-Driven Simulation Framework for Evaluating Password Strength

## Student Details
- Tobby Vincent Otieno (I132/G/4546/22)
- Willis Otieno (I132/P/2485/21)

## Institution
School of Informatics and Innovative Systems, Jaramogi Oginga Odinga University of Science and Technology

## 1. Background
Passwords remain the most used authentication method in many systems. However, weak and predictable passwords are still common. Existing password strength meters mostly use static rules (length, symbols, digits), which can misclassify real risk.

## 2. Problem Statement
Many users are told their password is strong by rule-based meters, yet the same passwords can be cracked quickly using dictionary or hybrid attacks. This gap creates false security.

## 3. Main Objective
To design and implement an AI-driven simulation framework that evaluates password strength more realistically.

## 4. Specific Objectives
1. Build and preprocess a password dataset.
2. Extract meaningful features from passwords.
3. Train a model to classify passwords as weak, medium, or strong.
4. Simulate brute-force, dictionary, and hybrid attacks.
5. Present results through a clear web interface.

## 5. Scope
The project focuses on password feature analysis, model-based classification, and controlled simulation of common attacks. It does not perform unauthorized real-world cracking.

## 6. Significance
1. Helps users create stronger passwords.
2. Supports institutions in better password policy enforcement.
3. Adds practical value to AI and cybersecurity research.

## 7. Methodology
- Research design: Experimental and simulation-based.
- Development model: Agile.

### Steps
1. Collect and clean password samples.
2. Engineer features: length, character mix, entropy, sequence patterns.
3. Train and test classifier.
4. Implement attack simulation module.
5. Integrate with Flask web app.
6. Test for functionality, accuracy, and performance.

## 8. System Overview
### Inputs
- User password text

### Processing
1. Feature extraction
2. Strength classification
3. Attack simulation

### Outputs
- Predicted strength class
- Risk level
- Estimated crack-time bucket
- Improvement hints

## 9. Tools and Technologies
- Python
- Flask
- Custom ML-style classifier (prototype)
- Password dictionary datasets

## 10. Testing Plan
1. Unit testing for each module.
2. Integration testing for full flow.
3. Accuracy checks on labeled samples.
4. Performance checks for response time.

## 11. Expected Results
1. Better realism than static strength meters.
2. More actionable security feedback to users.
3. Working prototype for demonstration and future extension.

## 12. Project Timeline (9 Weeks)
1. Week 1-2: Requirements, literature, dataset setup.
2. Week 3-4: Feature engineering and labeling.
3. Week 5-6: Model training and evaluation.
4. Week 7: Attack simulation module.
5. Week 8: UI integration.
6. Week 9: Testing and final documentation.

## 13. Risks and Mitigation
1. Small dataset risk: expand and balance data.
2. Model bias risk: evaluate with diverse samples.
3. Misuse risk: enforce controlled, ethical use.

## 14. Conclusion
This proposal presents a practical framework that combines AI prediction and attack simulation to improve password strength evaluation beyond rule-only methods.
