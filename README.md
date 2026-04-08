\# 🚑 Smart Ambulance Traffic Clearance using Reinforcement Learning



\---



\## 📌 Problem Statement



Ambulance response delays are primarily caused by traffic congestion, lack of early awareness, and poor coordination at intersections, where a significant portion of delays occur. Existing systems mainly focus on route optimization or signal preemption, but they do not provide early junction-level coordination, intelligent prioritization, or real-time decision support when multiple ambulances are present.



\---



\## 💡 Proposed Solution



To address this problem, the proposed \*\*Smart Ambulance Traffic Clearance System\*\* introduces a real-time, geofence-based coordination mechanism.



The system:



\- Continuously tracks ambulance movement using distance/GPS simulation  

\- Detects when it enters predefined \*\*geofenced zones around junctions\*\*  

\- Sends early alerts to:

&#x20; - 🚓 Traffic police  

&#x20; - 🖥️ Control room  

&#x20; - 📢 Public display systems  



This enables \*\*proactive traffic clearance before the ambulance reaches the intersection\*\*.



\---



\## 🧠 System Functionality



The system supports both:



\### ✔ Manual Mode

\- Driver selects exit direction manually  



\### ✔ Intelligent Mode

\- Automatically:

&#x20; - Recommends nearest hospital  

&#x20; - Determines optimal route  

&#x20; - Selects exit direction  



\---



\## 🤖 Machine Learning Components



The system integrates ML models for intelligent decision-making:



\- \*\*Isolation Forest\*\*

&#x20; - Detects anomalies in GPS/speed data  



\- \*\*Gradient Boosting\*\*

&#x20; - Estimates arrival time  

&#x20; - Prioritizes ambulance  



\- \*\*K-Nearest Neighbors (KNN)\*\*

&#x20; - Recommends nearest hospital  

&#x20; - Determines optimal route and exit direction  



\---



\## 🧠 System Flow (RL-Based Simulation)



The implemented RL-based environment follows four stages:



\### 🟢 1. Traffic Optimization Phase

\- Ambulance is far from junction  

\- Signals operate based on traffic congestion  



\---



\### 🟡 2. Preparation Phase

\- Ambulance approaches junction  

\- Signals gradually prioritize ambulance direction  



\---



\### 🔴 3. Geofence Alert Phase

\- Ambulance enters geofence region  

\- 🚨 Alert is triggered BEFORE reaching junction  

\- Traffic police and public are notified  

\- Vehicles begin clearing early  



\---



\### 🟣 4. Final Clearance Phase

\- Signal gives full priority to ambulance  

\- Ambulance passes smoothly without stopping  



\---



\## 🎯 Key Innovation



\- Geofence-based early alert system  

\- Proactive traffic control (not reactive)  

\- Dynamic signal adaptation  

\- Real-time coordination mechanism  

\- Scalable smart-city solution  



\---



\## ⚙️ Tech Stack



\- Python  

\- FastAPI  

\- Reinforcement Learning (custom environment)  

\- Docker (deployment)  



\---



\## 🎯 Reward Strategy



| Condition | Reward |

|----------|--------|

Traffic cleared | +5 |

Alert triggered | +30 |

Ambulance cleared | +100 |

Traffic waiting | Negative penalty |

No alert in geofence | −40 |



\---



\## 🚀 How to Run the Project



\### Step 1: Install dependencies



```bash

pip install fastapi uvicorn

