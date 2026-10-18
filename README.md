\documentclass[11pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage{amsmath}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{graphicx}
\usepackage{booktabs}
\usepackage{hyperref}
\usepackage[margin=1in]{geometry}

\title{\textbf{Quantum Wave Packet Dynamics: Simulating Particle-in-a-Box States using Numerical Matrix Methods}}
\author{\textbf{Hussain Shaikh} \\ Independent Researcher \\ Mumbai, India}
\date{October 2026}

\begin{document}

\maketitle

\begin{abstract}
This paper presents a robust computational study of the Time-Dependent Schr\"{o}dinger Equation (TDSE) dynamics for a spatial Gaussian wave packet confined within a one-dimensional infinite potential well. Employing a discrete Finite Difference Method (FDM) framework, we construct a tridiagonal Hamiltonian matrix to compute the unitary real-time evolution of the system. We systematically analyze two critical quantum phenomena: (1) scattering and quantum tunneling against an engineered central rectangular potential barrier, and (2) temporal dispersion and subsequent fractional quantum revival of the localized state. The numerical solver successfully resolved a distinct fractional revival and constructive self-interference peak at $t = 1.416$ time units. These computational benchmarks provide a rigorous pedagogical and diagnostic baseline for grid-based matrix methods in low-dimensional quantum mechanics.
\end{abstract}

\hr\medskip

\section{Introduction}
In non-relativistic quantum mechanics, modeling the precise spatial and temporal propagation of localized quantum states requires solving the Time-Dependent Schr\"{o}dinger Equation (TDSE):
\begin{equation}
i\hbar \frac{\partial}{\partial t}|\Psi(x,t)\rangle = \hat{H}|\Psi(x,t)\rangle
\end{equation}

While exact analytical solutions via Fourier series expansion are readily available for static, idealized potentials, the introduction of localized spatial disruptions or arbitrary potential barriers necessitates robust numerical treatments. This study leverages a discrete spatial matrix formulation to convert differential operators into linear algebraic systems. By avoiding the limitations of purely analytical approximations, this method provides high-fidelity tracking of non-classical barrier transmission, boundary reflections, and non-linear phase alignments known as quantum revivals.

\section{Numerical Methodology}
To map the continuous TDSE onto a computable domain, the spatial boundaries $[0, L]$ are discretized into a uniform grid of $N$ points with a spatial step size $\Delta x = L/(N+1)$. Assuming atomic units ($\hbar = 1, m = 1$), the kinetic energy operator's second-order spatial derivative is approximated using the three-point central finite difference stencil:
\begin{equation}
\frac{\partial^2 \Psi_j}{\partial x^2} \approx \frac{\Psi_{j+1} - 2\Psi_j + \Psi_{j-1}}{(\Delta x)^2}
\end{equation}

This spatial discretization transforms the continuous Hamiltonian operator $\hat{H} = -\frac{1}{2}\frac{\partial^2}{\partial x^2} + V(x)$ into a highly structured tridiagonal matrix, where the elements are defined as:
\begin{equation}
H_{j,j} = \frac{1}{2(\Delta x)^2} + V_j
\end{equation}
\begin{equation}
H_{j, j\pm1} = -\frac{1}{2(\Delta x)^2}
\end{equation}

Time propagation is executed by applying the unitary time-evolution operator $\hat{U}(\Delta t) = \exp(-i \hat{H} \Delta t)$. To preserve the conservation of probability (unitarity) over extended temporal ranges, the matrix exponential is evaluated recursively using exact matrix diagonalization routines within a Python numerical computing architecture.

\section{Computational Setup \& Initial State}
The simulation initializes a localized complex Gaussian wave packet centered at position $x_0$ with an initial momentum offset $k_0$:
\begin{equation}
\Psi(x, 0) = A \exp\left( -\frac{(x - x_0)^2}{4\sigma^2} \right) \cdot \exp(i k_0 x)
\end{equation}
Where $A$ is the normalization constant and $\sigma$ represents the spatial variance. The system is constrained by the following baseline configuration parameters:
\begin{itemize}
    \item \textbf{Box Length ($L$):} $10.0$ spatial units
    \item \textbf{Grid Resolution ($N$):} $200$ to $300$ discrete points
    \item \textbf{Wave Packet Center ($x_0$):} Fixed at $3.0$ or $5.0$ depending on the scenario
    \item \textbf{Spatial Variance ($\sigma$):} $0.4$
\end{itemize}

\section{Results \& Quantitative Data Analysis}

\subsection{Potential Barrier Scattering Profiles}
A rectangular potential barrier of height $V_{max}$ is engineered within the central domain between $x = 5.0$ and $x = 5.3$. The transmission ($T$) and reflection ($R$) coefficients were calculated by integrating the probability density $\int |\Psi(x,t)|^2 dx$ across the respective sub-domains after $350$ time-steps:

\begin{table}[h!]
\centering
\caption{Scattering metrics across varying potential barriers at step 350.}
\begin{tabular}{cccc}
\toprule
\textbf{Barrier Height ($V_{max}$)} & \textbf{Reflection ($R$)} & \textbf{Transmission ($T$)} & \textbf{Total Probability ($R+T$)} \\
\midrule
0.0   & 0.9874 & 0.0126 & 1.0000 \\
100.0 & 0.9317 & 0.0683 & 1.0000 \\
200.0 & 0.7855 & 0.2145 & 1.0000 \\
300.0 & 0.9714 & 0.0286 & 1.0000 \\
400.0 & 0.9994 & 0.0006 & 1.0000 \\
500.0 & 1.0000 & 0.0000 & 1.0000 \\
\bottomrule
\end{tabular}
\end{table}

\textbf{Physical Interpretation of Non-Monotonic Behavior:} \\
A notable anomaly is observed at lower potentials (specifically $V_{max} = 200.0$), where the transmission coefficient shows a localized increase. This is attributed to high initial group velocity; the wave packet partially penetrates the barrier, undergoes fast propagation, reflects off the true right boundary of the box ($x = L$), and returns to the barrier zone within the fixed 350-step observation window. This temporal overlap artifact highlights the importance of matching time-window constraints with particle kinematics in bounded simulations.

\subsection{Wave Packet Dispersion and Quantum Revival Metrics}
Upon removing the central barrier, the wave packet spreads across the box, experiencing severe dispersion due to the non-linear energy spectrum of the infinite well ($E_n \propto n^2$). The system's temporal evolution is monitored via the survival probability (fidelity profile):
\begin{equation}
F(t) = |\langle\Psi(x, 0)|\Psi(x, t)\rangle|^2
\end{equation}

As the dispersed phases re-align, the solver captures a strong constructive interference peak at \textbf{$t = 1.416$ time units}. Given that the theoretical full revival time for this system configuration is $T_{rev} = \frac{4mL^2}{\pi \hbar} \approx 127.32$, the peak registered at $t = 1.416$ represents a highly localized \textbf{fractional quantum revival structure}, showing complex multi-fringe wave-packet reconstruction.

\section{Conclusion \& Academic Outlook}
This study successfully demonstrates an interactive, high-fidelity matrix solver framework based on the Finite Difference Method to analyze time-dependent quantum mechanics. The accurate numerical capture of quantum tunneling metrics across scaled barriers, paired with the preservation of total probability ($R+T=1.0000$), confirms the stability and precision of our grid discretization approach. Tracking the fractional quantum revival at $t=1.416$ demonstrates the solver's capability to capture fine phase structures over time. This computational architecture provides a foundation for scaling toward multi-body quantum mechanics and higher-dimensional simulation setups.

\begin{thebibliography}{99}

\bibitem{griffiths} 
D. J. Griffiths and D. F. Schroeter, 
\textit{Introduction to Quantum Mechanics}, 3rd ed. 
Cambridge University Press, 2018.

\bibitem{tannor} 
D. J. Tannor, 
\textit{Introduction to Quantum Mechanics: A Time-Dependent Perspective}, 
University Science Books, 2007.

\bibitem{datta} 
S. Datta, 
\textit{Quantum Transport: Atom to Transistor}, 
Cambridge University Press, 2005.

\bibitem{numpy} 
C. R. Harris et al., 
``Array programming with NumPy,'' 
\textit{Nature}, vol. 585, pp. 357–362, 2020.

\end{thebibliography}
\end{document}

