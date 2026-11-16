\documentclass[10pt,twocolumn,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage{amsmath}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{graphicx}
\usepackage{booktabs}
\usepackage{cite} 
\usepackage[margin=0.75in]{geometry}
\usepackage{grffile}

\title{\textbf{Quantum Wave Packet Dynamics: Simulating Particle-in-a-Box States using Numerical Matrix Methods}}
\author{
  \textbf{Hussain Shaikh} \\ 
  \small Independent Researcher, Mumbai, India \\
  \small \texttt{hussainscientific783@gmail.com}
}
\date{\small October 2026}
\begin{document}
\twocolumn[
\begin{@twocolumnfalse}
\maketitle
  \begin{abstract}
  This paper presents a robust computational study of the Time-Dependent Schrödinger Equation (TDSE) dynamics for a spatial Gaussian wave packet confined within a one-dimensional infinite potential well. Employing a discrete Finite Difference Method (FDM) framework, we construct a tridiagonal Hamiltonian matrix to compute the unitary real-time evolution of the system. We systematically analyze two critical quantum phenomena: (1) scattering and quantum tunneling against an engineered central rectangular potential barrier, and (2) temporal dispersion and subsequent fractional quantum revival of the localized state. The numerical solver successfully resolved a distinct fractional revival and constructive self-interference peak at $t=1.416$ time units. These computational benchmarks provide a rigorous pedagogical and diagnostic baseline for grid-based matrix methods in low-dimensional quantum mechanics.
  \end{abstract}
  \noindent \textbf{Keywords:} Time-Dependent Schrödinger Equation, Finite Difference Method, Quantum Tunneling, Fractional Quantum Revival, Infinite Potential Well
  \vspace{1.5em}
\end{@twocolumnfalse}
]
\section{Introduction}
In non-relativistic quantum mechanics, modeling the precise spatial and temporal propagation of localized quantum states requires solving the Time-Dependent Schrödinger Equation (TDSE):\cite{griffiths2018}
\begin{equation}
i\hbar\frac{\partial}{\partial t}|\Psi(x,t)\rangle=\hat{H}|\Psi(x,t)\rangle 
\end{equation}
While exact analytical solutions via Fourier series expansion are readily available for static, idealized potentials, the introduction of localized spatial disruptions or arbitrary potential barriers necessitates robust numerical treatments. This study leverages a discrete spatial matrix formulation to convert differential operators into linear algebraic systems. By avoiding the limitations of purely analytical approximations, this method provides high-fidelity tracking of non-classical barrier transmission, boundary reflections, and non-linear phase alignments known as quantum revivals.

\section{Numerical Methodology}
To map the continuous TDSE onto a computable domain, the spatial boundaries $[0, L]$ are discretized into a uniform grid of $N$ points with a spatial step size $\Delta x=L/(N+1)$. Assuming atomic units $(\hbar=1,m=1)$, the kinetic energy operator's second-order spatial derivative is approximated using the three-point central finite difference stencil:\cite{smith1985}
\begin{equation}
\frac{\partial^{2}\Psi_{j}}{\partial x^{2}}\approx\frac{\Psi_{j+1}-2\Psi_{j}+\Psi_{j-1}}{(\Delta x)^{2}} 
\end{equation}
This spatial discretization transforms the continuous Hamiltonian operator $\hat{H}=-\frac{1}{2}\frac{\partial^{2}}{\partial x^{2}}+V(x)$ into a highly structured tridiagonal matrix, where the elements are defined as:
\begin{equation}
H_{j,j}=\frac{1}{2(\Delta x)^{2}}+V_{j}
\end{equation}
\begin{equation}
H_{j,j\pm1}=-\frac{1}{2(\Delta x)^{2}}
\end{equation}
Time propagation is executed by applying the unitary time-evolution operator $\hat{U}(\Delta t)=\exp(-i\hat{H}\Delta t)$. To preserve the conservation of probability (unitarity) over extended temporal ranges, the matrix exponential is evaluated recursively using exact matrix diagonalization routines within a Python numerical computing architecture \cite{numpy2020}.

\section{Computational Setup \& Initial State}
The simulation initializes a localized complex Gaussian wave packet centered at position $x_{0}$ with an initial momentum offset $k_{0}$:
\begin{equation}
\Psi(x,0)=A \exp\left(-\frac{(x-x_{0})^{2}}{4\sigma^{2}}\right)\cdot \exp(ik_{0}x)
\end{equation}
Where $A$ is the normalization constant and $\sigma$  represents the spatial variance. The system is constrained by the following baseline configuration parameters:
\begin{itemize}
    \item \textbf{Box Length ($L$):} 10.0 spatial units
    \item \textbf{Grid Resolution ($N$):} 200 to 300 discrete points
    \item \textbf{Wave Packet Center ($x_{0}$):} Fixed at 3.0 or 5.0 depending on the scenario
    \item \textbf{Spatial Variance ($\sigma$):} 0.4
\end{itemize}

\section{Results \& Quantitative Data Analysis}

\subsection{Potential Barrier Scattering Profiles}
A rectangular potential barrier of height $V_{max}$ is engineered within the central domain between $x=5.0$ and $x=5.3$. The transmission ($T$) and reflection ($R$) coefficients were calculated by integrating the probability density $\int|\Psi(x,t)|^{2}dx$ across the respective sub-domains after 350 time-steps:

\begin{table*}[ht]
\centering
\caption{Scattering metrics across varying potential barriers at step 350.}
\begin{tabular}{cccc}
\toprule
\textbf{Barrier Height ($V_{max}$)} & \textbf{Reflection ($R$)} & \textbf{Transmission ($T$)} & \textbf{Total Probability ($R+T$)} \\ \midrule
0.0   & 0.9874 & 0.0126 & 1.0000 \\
100.0 & 0.9317 & 0.0683 & 1.0000 \\
200.0 & 0.7855 & 0.2145 & 1.0000 \\
300.0 & 0.9714 & 0.0286 & 1.0000 \\
400.0 & 0.9994 & 0.0006 & 1.0000 \\
500.0 & 1.0000 & 0.0000 & 1.0000 \\ \bottomrule
\end{tabular}
\end{table*}

\noindent \textbf{Physical Interpretation of Non-Monotonic Behavior:} \\
A notable anomaly is observed at lower potentials (specifically $V_{max}=200.0$) where the transmission coefficient shows a localized increase. This is attributed to high initial group velocity; the wave packet partially penetrates the barrier, undergoes fast propagation, reflects off the true right boundary of the box $(x=L)$, and returns to the barrier zone within the fixed 350-step observation window. This temporal overlap artifact highlights the importance of matching time-window constraints with particle kinematics in bounded simulations.

\subsection{Wave Packet Dispersion and Quantum Revival Metrics}
Upon removing the central barrier, the wave packet spreads across the box, experiencing severe dispersion due to the non-linear energy spectrum of the infinite well $(E_{n}\propto n^{2})$. The system's temporal evolution is monitored via the survival probability (fidelity profile):
\begin{equation}
F(t)=|\langle\Psi(x,0)|\Psi(x,t)\rangle|^{2}
\end{equation}
As the dispersed phases re-align, the solver captures a strong constructive interference peak at $t=1.416$ time units. Given that the theoretical full revival time for this system configuration is $T_{rev}=\frac{4mL^{2}}{\pi\hbar}\approx127.32$, the peak registered at $t=1.416$ represents a highly localized fractional quantum revival structure \cite{robinett2004}, showing complex multi-fringe wave-packet reconstruction.

\section{Conclusion \& Academic Outlook}
This study successfully demonstrates an interactive, high-fidelity matrix solver framework based on the Finite Difference Method to analyze time-dependent quantum mechanics. The accurate numerical capture of quantum tunneling metrics across scaled barriers, paired with the preservation of total probability $(R+T=1.0000)$, confirms the stability and precision of our grid discretization approach. Tracking the chronological fractional quantum revival at $t=1.416$ demonstrates the solver's capability to capture fine phase structures over time. This computational architecture provides a foundation for scaling toward multi-body quantum mechanics and higher-dimensional simulation setups.

\subsection{Academic and Practical Weightage}
The architectural findings of this matrix solver carry substantial weight for both advanced low-dimensional quantum diagnostics and state-engineering frameworks. While traditional continuous approximations fail when tracking highly localized quantum states under sudden potential disruptions, this discrete finite difference matrix setup handles boundary reflections cleanly without losing global information. 

Furthermore, the stable computational runtime verified for grid dimensions up to $N = 300$ establishes a reliable baseline for labs that test quantum devices, semiconductor components, or automated wave manipulation setups. Using a unitary matrix approach prevents artificial dissipation or decay trends over long time steps, providing high precision during turbulent state propagation.

\subsection{Future Research Outlook}
Our current matrix solver provides a stable platform for single-particle simulations, but there are several clear areas where this framework can be expanded:

\begin{itemize}
    \item \textbf{Higher Spatial Dimensions:} The most immediate step is moving from a one-dimensional box to 2D and 3D geometries. This expansion will let us study how cross-coordinate coupling affects wave packet scattering, which is necessary for modeling realistic physical systems like quantum dots or nanostructures.
    \item \textbf{Adaptive Grid Schemes:} Instead of using a fixed spatial step size ($\Delta x$) across the entire domain, incorporating an adaptive mesh refinement technique would be highly beneficial. This would allow the grid to automatically tighten only near the boundaries of the potential barrier, reducing unnecessary computational load while keeping the spatial resolution sharp where it matters most.
    \item \textbf{Alternative Time Propagation Methods:} While exact matrix diagonalization guarantees probability conservation, it can become computationally heavy for larger grids. We plan to compare our current approach against split-operator Fourier techniques and higher-order Runge-Kutta integration methods to find a better balance between execution speed and energy conservation.
    \item \textbf{Experimental Validation:} Finally, we aim to bridge the gap between our numerical results and physical reality. Testing our wave-packet dynamics against actual laboratory data from modern photonics networks or semiconductor components will help us evaluate the practical accuracy of our model under real-world experimental constraints.
\end{itemize}

\section*{Data and Code Availability}
The complete Python source code for this Finite Difference Method solver, along with the generated graphs and simulation datasets, is openly hosted and maintained in our GitHub repository at: https://github.com/hs3291753-sys/Computational-Physics-Projects.

\begin{thebibliography}{9}

\bibitem{griffiths2018} 
Griffiths, D. J., \& Schroeter, D. F. (2018). \textit{Introduction to Quantum Mechanics} (3rd ed.). Cambridge University Press.

\bibitem{smith1985} 
Smith, G. D. (1985). \textit{Numerical Solution of Partial Differential Equations: Finite Difference Methods} (3rd ed.). Oxford University Press.

\bibitem{numpy2020} 
Harris, C. R., et al. (2020). Array programming with NumPy. \textit{Nature}, 585(7825), 357–362.

\bibitem{robinett2004} 
Robinett, R. W. (2004). Quantum wave packet revivals. \textit{Physics Reports}, 392(1-2), 1–119.

\end{thebibliography}

\clearpage
\onecolumn



\section{Figures \& Graphical Analysis}
\label{sec:figures}

This section compiles the five critical figures generated from the numerical matrix simulations of quantum wave packet dynamics. Each visualization corresponds to specific spatial configurations, scattering limits, or long-term evolution phases within the infinite potential well domain.

\begin{figure}[htbp]
    \centering
    \includegraphics[width=0.70\textwidth]{Figure_1 matrix.png}
    \caption{Initial Gaussian wave packet configuration and spatial discretization grid inside the infinite potential well.}
    \label{fig:graph1}
\end{figure}


\begin{figure}[htbp]
    \centering
    \includegraphics[width=0.70\textwidth]{"Figure_1 4 quantum".png}
    \caption{Real-time wave packet scattering and penetration profiles against the central rectangular barrier.}
    \label{fig:graph2}

    \centering
  
\end{figure}


\begin{figure}[htbp]
    \centering
    \includegraphics[width=0.70\textwidth]{Figure_1revival.png}
    \caption{Long-term survival probability $F(t)$ mapping phase dispersion and fractional quantum revival structures.}
    \label{fig:graph3}
\end{figure}


\clearpage

\begin{figure}[!htbp]
    \centering
    \includegraphics[width=0.65\textwidth]{Figure_2 matrix.png}
    \caption{Wave packet spatial dispersion and broadening inside the infinite potential well during free evolution.}
    \label{fig:graph4}
\end{figure}



\begin{figure}[htbp]
    \centering
    \includegraphics[width=0.70\textwidth]{Figure_3 matrix.png}
    \caption{Wave packet configuration and barrier interaction profile during potential scattering analysis.}
    \label{fig:graph5}
\end{figure}

\end{document}
