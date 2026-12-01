"""HSTU B.Sc. in Computer Science and Engineering (CSE) syllabus data (effective Jan-Jun 2017).

Contains all 107 courses across Level 1–4, Semester I & II (including Option I–IV electives),
with credits, weekly contact hours, department/faculty mapping, and detailed syllabus content.
"""

from apps.academic.models import Course
from apps.users.constants import DEPARTMENT, FACULTY, faculty_for_department

C = Course.Credits

# Each entry:
# (code, title, credits, hours_per_week, level, term, option_group, dept_override, content)
SYLLABUS_COURSES = [
    # ------------------------------------------------------------------
    # Level 1 Semester I (9 courses, 19.00 credits, 22.00 hours/week)
    # ------------------------------------------------------------------
    (
        'CSE 101',
        'Fundamentals of Computer and Computing',
        C.CREDIT_2_00,
        2.0,
        'First',
        'I',
        None,
        None,
        '2.00 Credits, 2 Hours/Week\n\n'
        'Introduction: History and revolution, Basic organization of computer, Types of computer, '
        'Number systems, Types of memory, Types of software, Operating system, Databases, Application packages. '
        'Peripheral Devices: Input device, Output device, Storage, Display, Bus. '
        'Computer Networks: Computer networks, WWW, Network card and accessories, Brief idea on network '
        'operating systems and popular NOS like Windows NT, UNIX, Linux. '
        'Application Packages: Different application packages like Word processing, Spreadsheet analysis, '
        'Database handling. '
        'Number Systems: Binary, Octal and Hexadecimal; Addition, Subtraction, Multiplication, Division. '
        'Codes: BCD, Excess three and Gray codes; Error detecting codes and Error correcting codes. '
        'Programming Concept: Problem analysis, Algorithm build-up, Flowcharts and Pseudo-coding, '
        'Data types, Expressions, Control flow.',
    ),
    (
        'CSE 102',
        'Fundamentals of Computer and Computing Sessional',
        C.CREDIT_0_75,
        1.5,
        'First',
        'I',
        None,
        None,
        '0.75 Credits, 1.5 Hours/Week\n\n'
        'Laboratory works based on CSE 101 (Fundamentals of Computer and Computing).',
    ),
    (
        'CSE 103',
        'Discrete Mathematics',
        C.CREDIT_3_00,
        3.0,
        'First',
        'I',
        None,
        None,
        '3.00 Credits, 3 Hours/Week\n\n'
        'Logics and Proofs: Propositional logic, Applications of propositional logic, Propositional '
        'equivalences, Predicates and Quantifiers, Nested quantifiers, Rules of inference, Introduction to proofs. '
        'Set, Function, Sequence, Summation and Matrix: Sets, Set operations, Functions, Sequences and '
        'summations, Zero-One matrices, Boolean product. '
        'Number Theory: Divisibility and modular arithmetic, Integer representations and Algorithms, '
        'Primes and Greatest Common Divisors (GCD), Modular exponentiation. '
        'Induction: Mathematical induction. '
        'Counting: The basics of counting, the pigeonhole principle, Permutations and Combinations, '
        'Binomial coefficients and identities, Generalized permutations and combinations. '
        'Recursion: Applications of recurrence relations. '
        'Inclusion-Exclusion: Inclusion-Exclusion. '
        'Relations: Relations, their properties, Representing relations. '
        'Graphs: Graphs and graph models, Graph terminology and special types of graph, Euler and Hamilton paths. '
        'Trees: Spanning trees, Rooted trees, Binary trees, Huffman trees, Tree traversing.',
    ),
    (
        'MAT 101',
        'Mathematics I (Calculus and Co-ordinate Geometry)',
        C.CREDIT_3_00,
        3.0,
        'First',
        'I',
        None,
        'MATHEMATICS',
        '3.00 Credits, 3 Hours/Week\n\n'
        'Integral Calculus: Definitions of integration, Integration by the method of substitutions, '
        'Integration by parts, Standard integrals, Integration by the method of successive reduction, '
        'Definite integrals and its properties and use in summing series, Wallis formula, Improper integrals, '
        'Beta function and Gamma function, Area under a plane curve in Cartesian and polar co-ordinates, '
        'Area of the region enclosed by two curves in Cartesian and polar co-ordinates, Trapezoidal rule, '
        'Simpson\'s rule, Arc lengths of curves in Cartesian and polar co-ordinates, parametric and pedal '
        'equations, Volume of solids of revolution, Area of surface of revolution. '
        'Differential Calculus: Limits, Continuity and Differentiability, Successive differentiation of '
        'various types of functions, Leibniz\'s theorem, Rolle\'s theorem, Mean value theorem in finite forms, '
        'Taylor\'s and Maclaurin\'s theorems in finite and infinite forms, Lagrange\'s and Cauchy\'s form of '
        'remainders, Expansion of functions, Evaluation of indeterminate forms by L\'Hospital\'s rule, '
        'Partial differentiation, Euler\'s theorem, Tangent and Normal, Subtangent and subnormal in Cartesian '
        'and polar co-ordinates, Maximum and minimum values of functions of single variable, Points of inflexion, '
        'Curvature, Radius of curvature, Center of curvature. '
        'Co-ordinate Geometry: Transformation of co-ordinate axes and its uses, Equation of conics and its '
        'reduction to standard forms, Pair of straight lines, Homogeneous equations of second degree, '
        'Angle between a pair of straight lines, Circles, System of circles, Orthogonal circles, Radical axis, '
        'Radical center, Coaxial circles and limiting points, Equations of parabola, Ellipse and hyperbola in '
        'Cartesian and polar co-ordinates, Chord of contact, Pole and polar, Diameters, Conjugate diameters, '
        'Director circles and asymptotes.',
    ),
    (
        'PHY 103',
        'Physics (Electricity, Magnetism, Optics, Waves and Oscillations)',
        C.CREDIT_3_00,
        3.0,
        'First',
        'I',
        None,
        'PHYSICS',
        '3.00 Credits, 3 Hours/Week\n\n'
        'Charge, Electric Field and Gauss\'s Law: Simple phenomena in electrostatics, Electrostatic induction '
        'and charge density, Coulomb\'s law, Electric field and field strength, Point charge and dipole in an '
        'electric field, Electric flux, Gauss\'s law and applications, Electric potential, Equipotential surfaces, '
        'Capacitance and parallel plate capacitor with dielectric, Electric vectors, Energy stored in an electric field. '
        'Electric Current, Simple Circuits and Electrical Measurements: Current and Ohm\'s law, E.M.F. and '
        'potential difference, Kirchhoff\'s laws, Wheatstone bridge, Single and multi-loop circuits, Simple RC and '
        'RL circuits, Potentiometer, Moving coil Galvanometer, Ammeter, Voltmeter, Multimeter, Wattmeter and Energy meter. '
        'Magnetic Field and Force on Current: Coulomb\'s law, Magnetic field and strength, Magnetic force on current, '
        'Ampere\'s law, Biot-Savart law, Faraday\'s law of electromagnetic induction, Lenz\'s law. '
        'Magnetic Properties of Matter: Poles and dipoles, Dia-, Para- and Ferro-magnetism, Self and mutual '
        'inductance, Rise and decay of current in inductive circuit, Hysteresis and eddy current losses. '
        'Optics: Refraction and total internal reflection, Group and Phase velocity of light, Dispersion, '
        'Interference, Holography, Fresnel and Fraunhofer diffraction, Polarization of lightwave. '
        'Waves and Oscillations: Differential equation of a simple harmonic oscillator, Combination of SHM, '
        'Lissajous figures, Spring-mass system, Torsional pendulum, Damped and forced oscillation, Resonance, '
        'Progressive and stationary waves, Architectural acoustics, Reverberation and Sabine\'s formula.',
    ),
    (
        'PHY 104',
        'Physics (Electricity, Magnetism, Optics, Waves, and Oscillations) Sessional',
        C.CREDIT_1_50,
        3.0,
        'First',
        'I',
        None,
        'PHYSICS',
        '1.50 Credits, 3 Hours/Week\n\n'
        'Laboratory works based on PHY 103 (Physics: Electricity, Magnetism, Optics, Waves and Oscillations).',
    ),
    (
        'AIE 105',
        'Basic Mechanical Engineering',
        C.CREDIT_3_00,
        3.0,
        'First',
        'I',
        None,
        'AGRICULTURAL_AND_INDUSTRIAL_ENGINEERING',
        '3.00 Credits, 3 Hours/Week\n\n'
        'Thermodynamics: Zeroth, First and Second laws of Thermodynamics, Thermodynamics system and processes, '
        'Irreversibility and availability, Entropy, Sources of energy (conventional and renewable), IC engines, '
        'Refrigeration and Air Conditioning systems, Kinematics and dynamics of particles and Rigid bodies, '
        'Forces in trusses and frames. '
        'Heat-Transfer: Modes of heat transfer, One dimensional heat conduction, Resistance concept and '
        'electrical analogy.',
    ),
    (
        'ENG 101',
        'Communicative English',
        C.CREDIT_2_00,
        2.0,
        'First',
        'I',
        None,
        'ENGLISH',
        '2.00 Credits, 2 Hours/Week\n\n'
        'Reading: Skimming, Scanning, Interpretation, Reading short stories and Comprehension. '
        'Writing: Punctuation, Indenting, Abbreviation, Capitalization, Paragraph, Composition, Authorization '
        'letter, C.V writing, Notice, Memo, Tender, Precis, Report, Free composition, Creative writing. '
        'Grammar: Parts of speech, Phrase, Clause, Sentence, Right form of verb, Preposition, Correction, '
        'Joining, Changing. '
        'Phonetics and Phonology: Phonetics, Phonology, Vowel, Consonant, IPA transcription.',
    ),
    (
        'ENG 102',
        'Communicative English Sessional',
        C.CREDIT_0_75,
        1.5,
        'First',
        'I',
        None,
        'ENGLISH',
        '0.75 Credits, 1.5 Hours/Week\n\n'
        'Listening: Pronunciation, Audio listening, Vowel measurement. '
        'Speaking: Social English practice, Verbal and non-verbal communication, Regular practice in the class. '
        'Presentation: Presentation skill.',
    ),

    # ------------------------------------------------------------------
    # Level 1 Semester II (9 courses, 19.25 credits, 24.50 hours/week)
    # ------------------------------------------------------------------
    (
        'CSE 151',
        'Structured Programming Language',
        C.CREDIT_3_00,
        3.0,
        'First',
        'II',
        None,
        None,
        '3.00 Credits, 3 Hours/Week\n\n'
        'Introduction to Structured Programming Paradigm and Components of a C program: Basic I/O, Data types, '
        'Conditional logic, Switch case, Character, ASCII value. '
        'Operators: Arithmetic, Relational, Logical and Bitwise operators, Precedence and associativity. '
        'Functions (I, II, III): Void and value-returning functions, Local and global variables, Call by value '
        'and call by reference, Library functions, Header files, Passing arrays, Recursion, Scope and lifetime. '
        'Loops & Nested Loops: while, for, do-while loops, Entry and exit controlled loops, Formatted I/O. '
        'Arrays & Strings: 1D, 2D and multidimensional arrays, Character arrays vs strings, String library operations. '
        'Structures: Declaration, Accessing, Initialization, Array of structures. '
        'Pointers & Dynamic Memory Allocation: Pointer operations, Pointers with arrays and structures, '
        'Array of pointers, Function returning pointers, malloc, free, calloc, realloc. '
        'File Operation, Preprocessors and Macros.',
    ),
    (
        'CSE 152',
        'Structured Programming Language Sessional',
        C.CREDIT_1_50,
        3.0,
        'First',
        'II',
        None,
        None,
        '1.50 Credits, 3 Hours/Week\n\n'
        'Laboratory works based on CSE 151 (Structured Programming Language in C).',
    ),
    (
        'CSE 153',
        'Digital Logic Design',
        C.CREDIT_3_00,
        3.0,
        'First',
        'II',
        None,
        None,
        '3.00 Credits, 3 Hours/Week\n\n'
        'Overview: Introductory concepts, Number systems and codes. '
        'Logic Circuits: Gates, Boolean algebra, De Morgan\'s theorem, Half and full adders, Subtractor, '
        'Sum of products and product of sums, Mapping technique, Karnaugh map, Minimization of logic circuits. '
        'Combinational Circuits: Encoders and decoders, Comparators, Parity generator, Multiplexers, Demultiplexers. '
        'Sequential Circuits: State table, State diagram and State reduction, S-R, M/S, JK, D and T Flip-flops '
        'and Latches, Register, Asynchronous and synchronous counter, Counter applications, Memory, PAL, PLA. '
        'Converters: Analog to Digital (A/D) and Digital to Analog (D/A) conversion techniques.',
    ),
    (
        'CSE 154',
        'Digital Logic Design Sessional',
        C.CREDIT_1_50,
        3.0,
        'First',
        'II',
        None,
        None,
        '1.50 Credits, 3 Hours/Week\n\n'
        'Laboratory works based on CSE 153 (Digital Logic Design).',
    ),
    (
        'EEE 155',
        'Introduction to Electrical Engineering',
        C.CREDIT_3_00,
        3.0,
        'First',
        'II',
        None,
        'ELECTRICAL_AND_ELECTRONIC_ENGINEERING',
        '3.00 Credits, 3 Hours/Week\n\n'
        'Resistor: Properties, Types of resistors, Ohm\'s Law, Power, Energy, Efficiency. '
        'Series & Parallel DC Circuits: Kirchhoff\'s voltage and current laws, Voltage and current divider rules, '
        'Power distribution, Voltage regulation, DC Series-Parallel networks, Ladder networks. '
        'Methods of Analysis for DC Networks: Current source, Source conversion, Branch-current, Mesh and '
        'Nodal analysis, Bridge network, Y-Delta and Delta-Y conversions. '
        'Network Theorems (DC): Superposition, Thevenin\'s, Norton\'s, Maximum power transfer, Millman\'s, '
        'Substitution, Reciprocity. '
        'Capacitor & Inductor: Electric and magnetic fields, Capacitance and inductance, Charging and '
        'discharging, Energy storage, Series and parallel combinations, R-L, R-C and R-L-C circuits with DC input. '
        'Introduction to Sinusoidal Alternating Waveforms: Phase relations, Average and RMS values, '
        'Frequency response of R, L and C elements, Average power and Power factor, Rectangular and Polar form, Phasors.',
    ),
    (
        'EEE 156',
        'Introduction to Electrical Engineering Sessional',
        C.CREDIT_0_75,
        1.5,
        'First',
        'II',
        None,
        'ELECTRICAL_AND_ELECTRONIC_ENGINEERING',
        '0.75 Credits, 1.5 Hours/Week\n\n'
        'Laboratory works based on EEE 155 (Introduction to Electrical Engineering).',
    ),
    (
        'AIE 106',
        'Engineering Drawing and Auto CAD Sessional',
        C.CREDIT_1_50,
        3.0,
        'First',
        'II',
        None,
        'AGRICULTURAL_AND_INDUSTRIAL_ENGINEERING',
        '1.50 Credits, 3 Hours/Week\n\n'
        'Technical Lettering: One point, Projection of points and straight lines, Projection of simple solids, '
        'Cylinders, Cones, Parallelepiped and Pyramids in orthographic and isometric projections. '
        'Perspective Projection: Principles of perspective projection by orthographic method and Vanishing point.',
    ),
    (
        'MAT 105',
        'Mathematics II (Matrix, Ordinary and Partial Differential Equations, and Series Solutions)',
        C.CREDIT_3_00,
        3.0,
        'First',
        'II',
        None,
        'MATHEMATICS',
        '3.00 Credits, 3 Hours/Week\n\n'
        'Matrices: Definition and types of matrices, Algebra of matrices, Adjoint and inverse, Elementary '
        'transformations, Matrix polynomials, Cayley-Hamilton theorem with rank and nullity, Normal and '
        'canonical forms, Solution of linear equations, Eigenvalues and eigenvectors. '
        'Ordinary Differential Equation (ODE): Formation, Degree and order, Solution of first-order first-degree '
        'ODEs, First-order and higher-order homogeneous and non-homogeneous linear differential equations with '
        'constant coefficients, Engineering applications. '
        'Partial Differential Equations (PDE): Lagrange\'s method of solving first-order PDE, Nonlinear first-order '
        'PDE (standard forms, Charpit\'s method), Second-order linear PDE with constant coefficients, Separation of variables. '
        'Series Solution: Method of Frobenius, Bessel\'s functions, Legendre\'s polynomials and their properties.',
    ),
    (
        'SOC 103',
        'Society and Technology',
        C.CREDIT_2_00,
        2.0,
        'First',
        'II',
        None,
        'SOCIOLOGY',
        '2.00 Credits, 2 Hours/Week\n\n'
        'Introduction: Sociology, Common sense and Science, Meaning of technology, Human-technology interaction. '
        'Social Complexities and Technological Change: Stages of social complexity, Diffusion of technologies. '
        'Modern Technology and Contemporary Society (Bangladesh): Innovation and adaptation, Social inequality, '
        'E-commerce, E-banking, E-governance, Hi-tech park and e-waste, Impacts of technology on workplace. '
        'The Information Technological Revolution: Historical sequence, Creation of the internet, Types of society. '
        'Globalization, Technology and Social Change: Privacy and censorship, Medical/Biotechnology/Genetics, '
        'Robotics and workforce, Global city. '
        'Population, Environment and Technology: Sustainable development from sociological perspective. '
        'The New Economy, Transformation of Work and Employment, Communication Revolutions, Mass Media and Cybercrime.',
    ),

    # ------------------------------------------------------------------
    # Level 2 Semester I (10 courses, 21.50 credits, 26.00 hours/week)
    # ------------------------------------------------------------------
    (
        'CSE 201',
        'Object Oriented Programming',
        C.CREDIT_3_00,
        3.0,
        'Second',
        'I',
        None,
        None,
        '3.00 Credits, 3 Hours/Week\n\n'
        'Introduction & Object Oriented Concepts: OOP overview, Modeling problems using OO concepts, '
        'Introduction to UML, Encapsulation, Inheritance and Polymorphism, OOP vs Procedural programming. '
        'Objects and Classes: Class and object, Attributes and methods, Constructors and destructors, '
        'Method overloading, Access control. '
        'I/O: Streams and files. '
        'Inheritance: Subclass, Superclass, Inheritance hierarchy, Overriding, Dynamic binding, Abstract class, '
        'Inner classes, Multiple inheritance, Interface. '
        'Exception Handling: Fundamentals, Exception types, Chained exceptions, Custom exception subclasses. '
        'Generics or Templates: Generic classes and data types. '
        'Package/Namespace and Case Study using Object Oriented Programming.',
    ),
    (
        'CSE 202',
        'Object Oriented Programming (C++) Sessional',
        C.CREDIT_1_50,
        3.0,
        'Second',
        'I',
        None,
        None,
        '1.50 Credits, 3 Hours/Week\n\n'
        'Laboratory works based on CSE 201 (Object Oriented Programming using C++).',
    ),
    (
        'CSE 203',
        'Data Structures',
        C.CREDIT_3_00,
        3.0,
        'Second',
        'I',
        None,
        None,
        '3.00 Credits, 3 Hours/Week\n\n'
        'Introduction: Elementary data organization, Data structure operations, Algorithms, Complexity and '
        'asymptotic notations. '
        'Linear Data Structures: Arrays, Records and Pointers, Linked lists, Stacks, Queues, Recursion. '
        'Non-linear Data Structures: Binary tree representation and traversal, Binary Search Tree (BST), '
        'Heap (Min-heap, Max-heap, Fibonacci-heap), Priority queue, Heap sort, Segment tree, General tree '
        '(file system), AVL tree (rotation, insertion), Graphs, Graph representation and traversal (BFS, DFS), Graph coloring. '
        'String Processing: Storing strings, String operations, Word processing, Pattern matching algorithms. '
        'Sorting and Searching: Insertion sort, Selection sort, Merge sort, Radix sort, Searching, Hashing. '
        'Implementation with C, C++ (STL) and Java.',
    ),
    (
        'CSE 204',
        'Data Structures Sessional',
        C.CREDIT_1_50,
        3.0,
        'Second',
        'I',
        None,
        None,
        '1.50 Credits, 3 Hours/Week\n\n'
        'Laboratory works based on CSE 203 (Data Structures).',
    ),
    (
        'CSE 205',
        'Numerical Methods',
        C.CREDIT_2_00,
        2.0,
        'Second',
        'I',
        None,
        None,
        '2.00 Credits, 2 Hours/Week\n\n'
        'Introduction: Numerical computing, Errors in computation, Stability and convergence. '
        'Roots of Nonlinear Equations: Bisection, False position and Newton-Raphson method. '
        'Solution of Linear Equations: Gaussian elimination, Gauss-Jordan, Jacobi\'s and Gauss-Seidel method. '
        'Regression: Linear and exponential. '
        'Interpolation: Lagrange and Newton polynomials. '
        'Numerical Differentiation and Integration: Difference tables, Richardson extrapolation, Mid-point method, '
        'Trapezoidal and Simpson\'s 1/3 and 3/8 rules. '
        'Numerical Solution of ODE: Euler\'s method, Taylor series, Picard, Runge-Kutta method. '
        'Solution of PDE & Matrix Problems: Fadeev-Leverrier method, Eigenvalues, Eigenvectors and matrix inversion.',
    ),
    (
        'CSE 206',
        'Numerical Methods Sessional',
        C.CREDIT_0_75,
        1.5,
        'Second',
        'I',
        None,
        None,
        '0.75 Credits, 1.5 Hours/Week\n\n'
        'Laboratory works based on CSE 205 (Numerical Methods).',
    ),
    (
        'EEE 209',
        'Electronic Devices and Circuits',
        C.CREDIT_3_00,
        3.0,
        'Second',
        'I',
        None,
        'ELECTRICAL_AND_ELECTRONIC_ENGINEERING',
        '3.00 Credits, 3 Hours/Week\n\n'
        'Introduction to Semiconductors: Properties, bonds and types. '
        'Semiconductor & Special Purpose Diodes: PN junction diode, V-I characteristics, LED, Zener diode. '
        'Diode Applications: Half-wave and full-wave rectifiers, Ripple factor, Filter circuits (Capacitor, LC, Pi), '
        'Clipping and clamping circuits, Voltage regulation. '
        'Bipolar Junction Transistors (BJT): NPN and PNP, CB/CE/CC configurations, Load line, Operating point, '
        'BJT biasing, Thermal runaway, Stabilization, Single-stage transistor amplifier, DC/AC equivalent circuits. '
        'Field Effect Transistors (FET): JFET and MOSFET construction, characteristics, Shockley\'s equation, DC biasing. '
        'Power Electronics: SCR, TRIAC, DIAC. '
        'Feedback Techniques, Op-Amps (inverting, non-inverting, integrators, differentiators, summing amplifiers), '
        'Oscillators, and Introduction to IC fabrication.',
    ),
    (
        'EEE 210',
        'Electronic Devices and Circuits Sessional',
        C.CREDIT_0_75,
        1.5,
        'Second',
        'I',
        None,
        'ELECTRICAL_AND_ELECTRONIC_ENGINEERING',
        '0.75 Credits, 1.5 Hours/Week\n\n'
        'Laboratory works based on EEE 209 (Electronic Devices and Circuits).',
    ),
    (
        'MAT 201',
        'Mathematics III (Vector, Complex Variable, Fourier Analysis and Laplace Transformation)',
        C.CREDIT_3_00,
        3.0,
        'Second',
        'I',
        None,
        'MATHEMATICS',
        '3.00 Credits, 3 Hours/Week\n\n'
        'Vector: Vector differentiation, Gradient, Divergence and Curl, Line, Surface and Volume integrals, '
        'Gauss\'s divergence theorem, Stokes\' theorem, Green\'s theorem in the plane, General coordinates. '
        'Complex Variable: Complex number system, Functions of a complex variable, Limits, Continuity, '
        'Cauchy-Riemann equations, Cauchy\'s Integral Theorem and Formula, Liouville\'s, Taylor\'s and '
        'Laurent\'s theorems, Singular points, Residues, Cauchy\'s Residue Theorem. '
        'Fourier Analysis: Real and complex Fourier series, Finite transform, Fourier integral and transforms, '
        'Boundary value problems of wave equations. '
        'Laplace Transforms: Forward and inverse Laplace transform, Properties, Derivatives and integrals, '
        'Unit-step and Dirac-Delta functions, Solution of differential equations and improper integrals.',
    ),
    (
        'STT 227',
        'Statistics (Introduction to Statistics and Probability)',
        C.CREDIT_3_00,
        3.0,
        'Second',
        'I',
        None,
        'STATISTICS',
        '3.00 Credits, 3 Hours/Week\n\n'
        'Statistics & Presentation of Data: Variables, Types and sources of data, Frequency distribution table, '
        'Graphs and diagrams, Stem-and-leaf plot, Box-and-Whisker plot. '
        'Characteristics of Data: Central tendency, Dispersion, Moments, Skewness and kurtosis, Trimmed mean. '
        'Bivariate Data Analysis: Correlation coefficient, Rank correlation, Simple and multiple regression analysis. '
        'Probability Theory: Approaches to probability, Additive and multiplicative rules, Conditional probability, '
        'Bayes\' theorem. '
        'Probability Distributions: Distribution function, Expectation, Moment & cumulant generating functions; '
        'Discrete (Bernoulli, Binomial, Poisson, Geometric, Hypergeometric) and Continuous (Normal, Uniform, '
        'Exponential, Gamma, Beta) distributions. '
        'Limit Theorems: Markov\'s and Chebyshev\'s inequality, Central Limit Theorem, Laws of Large Numbers.',
    ),

    # ------------------------------------------------------------------
    # Level 2 Semester II (10 courses, 20.00 credits, 26.00 hours/week)
    # ------------------------------------------------------------------
    (
        'CSE 254',
        'Object Oriented Programming (Java) Sessional',
        C.CREDIT_1_50,
        3.0,
        'Second',
        'II',
        None,
        None,
        '1.50 Credits, 3 Hours/Week\n\n'
        'Introduction to Java programming, Object-Oriented programming, Dynamic memory allocation, '
        'Inheritance, Interface and Polymorphism, Exception handling, Files, Thread programming, '
        'Client-Server programming, GUI, Understanding Java enterprise level works using IDE.',
    ),
    (
        'CSE 255',
        'Algorithms Analysis and Design',
        C.CREDIT_3_00,
        3.0,
        'Second',
        'II',
        None,
        None,
        '3.00 Credits, 3 Hours/Week\n\n'
        'Introduction, Complexity Analysis & Recurrence Relations: Asymptotic notations, Substitution method, '
        'Recursion tree method, Master method. '
        'Divide-and-Conquer: Binary search, Powering a number, Fibonacci, Matrix multiplication, Strassen\'s algorithm. '
        'Sorting & Order Statistics: Insertion, Merge, Quick, Randomized Quick, Decision tree, Counting and Radix sort; '
        'Worst-case linear time order statistics. '
        'Graph Algorithms: Representation, Traversal, Topological sorting, Connected components. '
        'Dynamic Programming: Optimal substructure, Overlapping subproblems, LCS, Matrix Chain Multiplication. '
        'Greedy Method: Activity selection, Minimum spanning tree (Prim\'s, Kruskal\'s), Huffman coding. '
        'Shortest Paths & Network Flow: Dijkstra\'s, Bellman-Ford, Floyd-Warshall, Johnson\'s algorithm, '
        'Maximum flow, Max-flow min-cut, Bipartite matching. '
        'Backtracking/Branch-and-Bound (8-queen, 15-puzzle), Geometric Algorithms (Convex hull, Closest pair), '
        'and NP-Completeness (NP, NP-hard, NP-complete).',
    ),
    (
        'CSE 256',
        'Algorithms Analysis and Design Sessional',
        C.CREDIT_1_50,
        3.0,
        'Second',
        'II',
        None,
        None,
        '1.50 Credits, 3 Hours/Week\n\n'
        'Laboratory works based on CSE 255 (Algorithms Analysis and Design).',
    ),
    (
        'CSE 257',
        'Theory of Computation and Concrete Mathematics',
        C.CREDIT_3_00,
        3.0,
        'Second',
        'II',
        None,
        None,
        '3.00 Credits, 3 Hours/Week\n\n'
        'Introduction & Proofs: Automata theory, Computability theory, Mathematical notions, Proof by '
        'construction, contradiction and induction. '
        'Automata and Languages: Regular languages, Finite automata, Nondeterminism, Regular expressions, '
        'Non-regular languages, Context-free grammars, Pushdown automata, Non-context-free languages. '
        'Computability Theory: Church-Turing thesis, Turing machines and variants, Decidability, Halting problem, '
        'Reducibility, Post Correspondence Problem (PCP), Mapping reducibility, Recursion theorem. '
        'Complexity Theory: Time complexity (P, NP, NP-completeness), Space complexity (Savitch\'s theorem, '
        'PSPACE, L, NL, NL=coNL), Intractability, Approximation and probabilistic algorithms. '
        'Concrete Mathematics: Recurrence, Sums, Number theory, Generating functions, Discrete probability, Asymptotics.',
    ),
    (
        'CSE 258',
        'Theory of Computation and Concrete Mathematics Sessional',
        C.CREDIT_0_75,
        1.5,
        'Second',
        'II',
        None,
        None,
        '0.75 Credits, 1.5 Hours/Week\n\n'
        'Laboratory works based on CSE 257 (Theory of Computation and Concrete Mathematics).',
    ),
    (
        'CSE 259',
        'Computer Architecture and Organization',
        C.CREDIT_3_00,
        3.0,
        'Second',
        'II',
        None,
        None,
        '3.00 Credits, 3 Hours/Week\n\n'
        'Micro-computer Organization: Carry look-ahead and carry-save adders, Multipliers (Booth\'s algorithm), '
        'Divider, Fixed and Floating-point (IEEE 754) representations, FSM representation. '
        'CPU & Instruction Sets: Accumulator-based CPU, RISC and CISC processors, Addressing modes, Basic MIPS ISA. '
        'ALUs & Pipelining: Fixed-point ALUs, Floating-point arithmetic circuits, Pipelined processing, '
        'Systolic arrays, Structural/Data/Control/Name hazards, Processor performance analysis. '
        'Memory Hierarchy: RAM, Cache mapping (direct-mapped, associative), Write-through and write-back caches, '
        'Non-blocking and pipelined caches, Memory protection, Virtualization, Coherence and consistency. '
        'Processor Architecture: Superscalar, Out-of-order execution, Register renaming, Branch prediction, '
        'Speculative execution, Multithreaded, VLIW and SIMD processors. '
        'Control & I/O: Hardwired and Microprogrammed control design, Buses, Bus arbitration, Interrupts, DMA, Virtual memory.',
    ),
    (
        'ECE 259',
        'Digital Electronics and Pulse Techniques',
        C.CREDIT_3_00,
        3.0,
        'Second',
        'II',
        None,
        'ELECTRONICS_AND_COMMUNICATION_ENGINEERING',
        '3.00 Credits, 3 Hours/Week\n\n'
        'Digital Electronics: Diode logic gates, Transistor switches and gates, MOS gates; Logic families '
        '(TTL, ECL, IIL, CMOS), Propagation delay, Noise immunity, Open-collector and high-impedance gates, '
        'Electronic circuits for flip-flops, Counters, Registers, Memory systems, PLAs, A/D and D/A converters, '
        'S/H circuits, LED, LCD, Optically coupled oscillators, Non-linear Op-Amp applications and analog switches. '
        'Pulse Techniques: Linear wave shaping, Diode wave shaping, Clipping and clamping circuits, Comparator '
        'circuits, Switching circuits, Pulse transformers, Pulse transmission and generation, Monostable, '
        'Bistable and Astable multivibrators, Schmitt trigger, Blocking oscillators, Time-base and timing circuits, '
        'Voltage and current sweeps.',
    ),
    (
        'ECE 260',
        'Digital Electronics and Pulse Techniques Sessional',
        C.CREDIT_0_75,
        1.5,
        'Second',
        'II',
        None,
        'ELECTRONICS_AND_COMMUNICATION_ENGINEERING',
        '0.75 Credits, 1.5 Hours/Week\n\n'
        'Laboratory works based on ECE 259 (Digital Electronics and Pulse Techniques).',
    ),
    (
        'ACT 205',
        'Financial and Managerial Accounting',
        C.CREDIT_2_00,
        2.0,
        'Second',
        'II',
        None,
        'ACCOUNTING',
        '2.00 Credits, 2 Hours/Week\n\n'
        'Financial Accounting: Basic accounting concepts, Accounting as an Information System, Computerized '
        'accounting system, Conceptual framework, Double-entry mechanism, Accounting equation, Journal accounting, '
        'Posting to ledger accounts, Trial balance, Adjusting entries, Adjusted trial balance, Financial statements. '
        'Cost and Management Accounting: Cost concepts, Classifications and functions, Job order costing, '
        'Job cost sheet, Cost allocation, Cost-volume-profit analysis, Variable costing vs absorption costing. '
        'Short-term Investment Decision: Relevant and differential cost analysis.',
    ),
    (
        'CSE 252',
        'Application Development Sessional',
        C.CREDIT_1_50,
        3.0,
        'Second',
        'II',
        None,
        None,
        '1.50 Credits, 3 Hours/Week\n\n'
        'Project work based on C language or Object Oriented Programming (C++ or Java) incorporating data '
        'structures and standard algorithms (e.g., graphics/gaming project or practical IT tool). Innovative '
        'project ideas using other scripting/programming languages or tools may be accepted with consent of '
        'the Chairman/supervisor.',
    ),

    # ------------------------------------------------------------------
    # Level 3 Semester I (8 courses, 18.50 credits, 23.00 hours/week)
    # ------------------------------------------------------------------
    (
        'CSE 303',
        'Database',
        C.CREDIT_3_00,
        3.0,
        'Third',
        'I',
        None,
        None,
        '3.00 Credits, 3 Hours/Week\n\n'
        'Introduction: Database system concepts, Purpose, View of data, Data models, Conventional file '
        'processing, Transaction management, Storage management, Database administrator. '
        'Database Models: Entity-Relationship (ER) model, Relational model, Network model, Hierarchical model. '
        'Database Design: Functional dependencies and normal forms, Object-oriented, Distributed, Multimedia, '
        'Object-relational and Intelligent databases. '
        'Database Languages: SQL, Relational algebra, Integrity constraints, PL/SQL and applications. '
        'File System Structure: File organization and retrieval, File indexing, Hashing. '
        'Database Components: Data dictionary, Security, Transaction, Recovery, Concurrency control.',
    ),
    (
        'CSE 304',
        'Database Sessional',
        C.CREDIT_1_50,
        3.0,
        'Third',
        'I',
        None,
        None,
        '1.50 Credits, 3 Hours/Week\n\n'
        'Laboratory works based on CSE 303 (Database).',
    ),
    (
        'CSE 305',
        'Software Engineering',
        C.CREDIT_3_00,
        3.0,
        'Third',
        'I',
        None,
        None,
        '3.00 Credits, 3 Hours/Week\n\n'
        'Concepts & Project Management: Software engineering paradigms, SDLC phases, Process and project metrics, '
        'Project planning, Risk analysis and management, Scheduling and tracking. '
        'Analysis & Design: Requirement analysis, Analysis and data modeling, Architectural design, UI design. '
        'Object Oriented Software Design: Iterative development, Unified Process, Waterfall lifecycle, Use case '
        'modeling, Sequence diagrams, Domain model, UML diagrams, GRASP patterns (Information expert, Creator, '
        'Low coupling, High cohesion, Polymorphism, Pure fabrication, Indirection), GoF Design Patterns '
        '(Adapter, Factory, Singleton, Strategy, Composite, Facade, Observer). '
        'Software Testing: White-box and black-box testing, Basis path testing, Unit, Integration, Validation, '
        'Regression and System testing, Debugging. '
        'Maintenance & Quality Assurance: Maintenance cost models, Quality factors and metrics, Reliability, '
        'Availability and safety, Function-point metrics.',
    ),
    (
        'CSE 307',
        'Microprocessor and Interfacing',
        C.CREDIT_3_00,
        3.0,
        'Third',
        'I',
        None,
        None,
        '3.00 Credits, 3 Hours/Week\n\n'
        'Microprocessors: Evolution, Internal architecture of Intel 8085 and 8086/8088, Instruction set and '
        'format, Machine and assembly language programming, Interrupt structure, DMA, I/O operations, '
        'Coprocessor, Multiprocessor systems, Intel 80286/80386 memory management and protection modes. '
        'Next Generation Microprocessors: Intel Core architecture (Dual core, Core 2, Core i3/i5/i7), '
        'Mobile processors (ARM, Helio, Atom). '
        'Microcontrollers: Embedded systems, 8051 microcontroller architecture, operation and instruction set. '
        'Interfacing: Computer I/O organization, Peripheral interfacing (Stepper motor, Transducers, Motors), '
        'Serial/Parallel ports, Bus systems (ISA, EISA, PCI, AGP, Memory Bus), Centronics, SCSI, USB, GPIB, '
        'Wireless interfacing and optical computing devices.',
    ),
    (
        'CSE 308',
        'Microprocessor and Interfacing Sessional',
        C.CREDIT_1_50,
        3.0,
        'Third',
        'I',
        None,
        None,
        '1.50 Credits, 3 Hours/Week\n\n'
        'Laboratory works based on CSE 307 (Microprocessor and Interfacing).',
    ),
    (
        'ECE 311',
        'Data Communication',
        C.CREDIT_3_00,
        3.0,
        'Third',
        'I',
        None,
        'ELECTRONICS_AND_COMMUNICATION_ENGINEERING',
        '3.00 Credits, 3 Hours/Week\n\n'
        'Introduction: Information concepts, Entropy, Information rate, Channel capacity, Transmission modes '
        'and impairments, Guided and unguided media, Fiber optics, Satellite communication frequency bands. '
        'Data Encoding and Multiplexing: Sampling principle, Nyquist rate, PAM, PWM, PPM, PCM, DPCM, Delta '
        'modulation, A-law and mu-law companding, ASK, FSK, PSK, QPSK, NRZ, Bipolar AMI, Manchester, QAM, '
        'B8ZS, HDB3, Constellation, BER, FDM, TDM. '
        'Data Link Control: Flow control, Error detection and control, HDLC. '
        'Switching: Circuit switching and Packet switching, Routing, X.25. '
        'ATM, Frame Relay and ISDN: Protocol architecture, ATM cells and adaptation layer, ISDN channels and protocols.',
    ),
    (
        'ECN 305',
        'Economics',
        C.CREDIT_2_00,
        2.0,
        'Third',
        'I',
        None,
        'ECONOMICS',
        '2.00 Credits, 2 Hours/Week\n\n'
        'Introduction: Definition and scope, Scarcity and choice, Opportunity cost, Factors of production, '
        'Microeconomics vs macroeconomics, Production possibility frontier. '
        'Demand and Supply: Laws, Shifts, Market equilibrium, Price ceiling and floor, Elasticity. '
        'Theory of Consumer Behavior: Utility analysis, Law of diminishing marginal utility, Cardinal vs ordinal '
        'utility, Indifference curve analysis, Budget constraints, Consumer equilibrium. '
        'Market: Perfect competition, Monopoly, Oligopoly. '
        'National Income: GNP, NI, Personal disposable income, Nominal vs real GNP, Growth, Productivity, '
        'Fiscal and Monetary Policy. '
        'Inflation and Unemployment: Measures, Types, Inflation-unemployment trade-off.',
    ),
    (
        'CSE 302',
        'Software Development Sessional',
        C.CREDIT_1_50,
        3.0,
        'Third',
        'I',
        None,
        None,
        '1.50 Credits, 3 Hours/Week\n\n'
        'Application-level database-oriented software development applying database systems, software '
        'engineering practices, and data structures. Includes requirement gathering, front-end development '
        '(Java/C++/etc.) and relational database back-end (Oracle/SQL Server/MySQL/etc.) for practical '
        'management systems.',
    ),

    # ------------------------------------------------------------------
    # Level 3 Semester II (10 courses, 18.50 credits, 23.00 hours/week)
    # ------------------------------------------------------------------
    (
        'CSE 353',
        'Operating System',
        C.CREDIT_3_00,
        3.0,
        'Third',
        'II',
        None,
        None,
        '3.00 Credits, 3 Hours/Week\n\n'
        'Introduction & Fundamentals: OS concepts, Computer and OS structures, Services and components, '
        'Multitasking, Multiprogramming, Time sharing, Buffering, Spooling. '
        'Process Management: Process concept, Scheduling, States, IPC, Client-server communication, Threading, '
        'Multithreading, Process synchronization. '
        'Concurrency Control & Deadlocks: Race conditions, Mutual exclusion, Semaphores, Monitors, Classical '
        'IPC problems; Deadlock characterization, detection, recovery, avoidance and prevention. '
        'Memory & Storage Management: Partitioning, Swapping, Paging, Segmentation, Virtual memory, Demand '
        'paging, Page replacement; I/O hardware/software, Disk structure and scheduling, Swap space, File systems. '
        'Protection, Security & Distributed Systems: Access matrix, Authentication, Threats, Encryption; '
        'Distributed OS, Distributed file systems. '
        'System Programming: Linux/Unix shell programming, C system programming, Make, Signals, Threads, IPC.',
    ),
    (
        'CSE 354',
        'Operating System Sessional',
        C.CREDIT_0_75,
        1.5,
        'Third',
        'II',
        None,
        None,
        '0.75 Credits, 1.5 Hours/Week\n\n'
        'Thread Programming: Creating threads and thread synchronization. '
        'Process & Concurrent Programming: Process ID, fork, exec, terminating and waiting for child processes, '
        'Users, groups and sessions. '
        'File Operations: File sharing across processes, File locking, Memory-mapped files, I/O schedulers. '
        'Communicating across Processes: Signals, Pipes, Message queues, Semaphores and Shared memory.',
    ),
    (
        'CSE 355',
        'Web Engineering',
        C.CREDIT_2_00,
        2.0,
        'Third',
        'II',
        None,
        None,
        '2.00 Credits, 2 Hours/Week\n\n'
        'Introduction to Web Engineering: Requirements engineering and modeling web applications, Architectures, '
        'Usability, Accessibility, Testing, Security, Semantic web, CMS concepts (Joomla, Drupal, WordPress). '
        'Server-Side Technology: LAMP stack, PHP/Perl, Web application frameworks, Web 2.0 and Web APIs. '
        'Front-End Technology: HTML, XHTML, XML, CSS styling, Layout, Selectors, DOM and JavaScript. '
        'Client Programming, MVC & Web APIs: AJAX, jQuery, Model-View-Controller pattern, REST, XML, JSON, RSS. '
        'Exercises & Plug-ins: JavaScript and PHP dynamic exercises, Browser extension development.',
    ),
    (
        'CSE 356',
        'Web Engineering Sessional',
        C.CREDIT_0_75,
        1.5,
        'Third',
        'II',
        None,
        None,
        '0.75 Credits, 1.5 Hours/Week\n\n'
        'Laboratory works based on CSE 355 (Web Engineering).',
    ),
    (
        'CSE 357',
        'Computer Networks',
        C.CREDIT_3_00,
        3.0,
        'Third',
        'II',
        None,
        None,
        '3.00 Credits, 3 Hours/Week\n\n'
        'Introduction: Network goals, Applications, Architectures, OSI reference model, ARPANET. '
        'LAN & WAN: Architecture and topology, Ethernet, Fast Ethernet, Token Ring, FDDI, IEEE 802.11, '
        'Bluetooth, VLANs, SONET, Frame Relay, ATM. '
        'Network Layer: Logical addressing, Internetworking, Routing protocols, IPv4 and IPv6, ICMP, IGMP, Forwarding. '
        'Transport Layer: Process-to-process delivery, TCP, UDP, SCTP, Congestion control and QoS. '
        'Application Layer: DNS, ASN.1, SNMP v2, SMTP, MIME, URL/URI, HTTP. '
        'Wireless & Mobile Networking: Cellular networks, Mobile IP, Ad Hoc networks, WSN, Wireless security. '
        'Network Security: Encryption, Message authentication, Hash functions, Public-key cryptography, Digital signatures.',
    ),
    (
        'CSE 358',
        'Computer Networks Sessional',
        C.CREDIT_0_75,
        1.5,
        'Third',
        'II',
        None,
        None,
        '0.75 Credits, 1.5 Hours/Week\n\n'
        'Laboratory works based on CSE 357 (Computer Networks).',
    ),
    (
        'CSE 359',
        'Compiler Design',
        C.CREDIT_3_00,
        3.0,
        'Third',
        'II',
        None,
        None,
        '3.00 Credits, 3 Hours/Week\n\n'
        'Introduction to Compilers: Introductory concepts, Types, Applications and phases of a compiler. '
        'Lexical Analysis: Role of lexical analyzer, Input buffering, Token specification and recognition, Symbol tables. '
        'Parsing: Context-free grammars (CFG), Top-down parsing. '
        'Syntax-Directed Translation: Syntax-directed definitions, Construction of syntax trees, Top-down translation. '
        'Type Checking: Type systems, Type expressions, Static and dynamic checking, Error recovery. '
        'Run-time Organization: Run-time storage organization and strategies. '
        'Intermediate Code Generation & Optimization: Intermediate languages, Declarations, Assignment statements, '
        'Principal sources of optimization, Code generation. '
        'Features of Common Compilers: C, Pascal, Fortran and Java compilers.',
    ),
    (
        'CSE 360',
        'Compiler Design Sessional',
        C.CREDIT_0_75,
        1.5,
        'Third',
        'II',
        None,
        None,
        '0.75 Credits, 1.5 Hours/Week\n\n'
        'Laboratory works based on CSE 359 (Compiler Design).',
    ),
    (
        'CSE 361',
        'Mathematical Analysis for Computer Science',
        C.CREDIT_3_00,
        3.0,
        'Third',
        'II',
        None,
        None,
        '3.00 Credits, 3 Hours/Week\n\n'
        'Linear Models: Modeling and measurement scales, Covariance, Correlation, Ordinary least squares, '
        'Statistical inference, Confidence intervals, Hypothesis testing, Multiple regression, Autocorrelation. '
        'Laplace & Fourier Transforms: Transform pairs, Solution of IVPs, Fourier series and transforms of '
        'continuous and discrete signals, DFT and FFT algorithm. '
        'Stochastic Processes & Markov Chains: Poisson and exponential processes, Stationary processes, '
        'Finite and continuous-time Markov chains, Birth-death process, State transition matrix, Steady-state distribution. '
        'Queuing Models: Kendall\'s notation, PASTA, Little\'s formula, M/M/1/K, M/M/c, M/M/c/c, D/M/1/B, '
        'M/D/1/B queues, Open Jackson network. '
        'Linear Optimization & Application of Number Theory: Linear programming, Sensitivity analysis, Duality theory.',
    ),
    (
        'CSE 352',
        'Web and Mobile Application Development Sessional',
        C.CREDIT_1_50,
        3.0,
        'Third',
        'II',
        None,
        None,
        '1.50 Credits, 3 Hours/Week\n\n'
        'Development of database-oriented web and/or mobile applications following software engineering practices, '
        'including requirement analysis, web front-end/back-end (ASP/JSP/PHP + Oracle/SQL Server/MySQL/SQLite) '
        'or mobile apps (Android, iOS, Windows).',
    ),

    # ------------------------------------------------------------------
    # Level 4 Semester I — Core (6 courses)
    # ------------------------------------------------------------------
    (
        'CSE 403',
        'Artificial Intelligence',
        C.CREDIT_3_00,
        3.0,
        'Fourth',
        'I',
        None,
        None,
        '3.00 Credits, 3 Hours/Week\n\n'
        'Introduction & Problem Spaces: AI problems, State space search, Production systems. '
        'Heuristic Search: Generate and Test, Hill climbing, Best-First Search, Problem reduction, '
        'Constraint satisfaction, Means-Ends analysis. '
        'Knowledge Representation & Predicate Logic: Representations and mappings, Predicate logic, '
        'Instance/Isa relationships, Resolution, Procedural vs declarative knowledge, Logic programming, '
        'Forward vs backward reasoning. '
        'Game Playing & Planning: Minimax, Alpha-Beta pruning, Iterative deepening; Blocks world, Goal stack planning. '
        'Understanding, NLP, Expert Systems & Fuzzy Logic: Syntactic/semantic/pragmatic processing, '
        'Expert system shells, Knowledge acquisition, Fuzzy sets, Membership functions, Hedges.',
    ),
    (
        'CSE 404',
        'Artificial Intelligence Sessional',
        C.CREDIT_0_75,
        1.5,
        'Fourth',
        'I',
        None,
        None,
        '0.75 Credits, 1.5 Hours/Week\n\n'
        'Implementing intelligent agents in Python, Prolog, or LISP: Backtracking & constraint satisfaction '
        '(8-queen, 8-puzzle, Crypt-arithmetic), BFS & production systems (Water jugs, Missionaries and cannibals), '
        'Heuristic & recursion (Tic-tac-toe, Blocks world, Goal stack planning, Tower of Hanoi), '
        'Question answering (Monkey and bananas problem).',
    ),
    (
        'CSE 405',
        'Computer Graphics and Image Processing',
        C.CREDIT_3_00,
        3.0,
        'Fourth',
        'I',
        None,
        None,
        '3.00 Credits, 3 Hours/Week\n\n'
        'Computer Graphics: OpenGL, Camera analogy (Viewing, Windowing, Clipping), Orthogonal and perspective '
        'projection, Normal and view vectors, 2D/3D transformations, Raster graphics (Line drawing, Anti-aliasing, '
        'Polygon filling), Hidden surface removal, Lighting models, Shading (Flat, Lambert, Phong), '
        'Texture mapping, Real-time animation. '
        'Image Processing: Image fundamentals, Image enhancement (Point processing, Spatial and frequency-domain '
        'filtering, Color image processing), Image restoration (Degradation model, Inverse filtering, Geometric '
        'transformations), Image segmentation (Edge detection, Thresholding, Region-oriented, Motion), Image compression.',
    ),
    (
        'CSE 406',
        'Computer Graphics and Image Processing Sessional',
        C.CREDIT_1_50,
        3.0,
        'Fourth',
        'I',
        None,
        None,
        '1.50 Credits, 3 Hours/Week\n\n'
        'Laboratory works using OpenGL, MATLAB, C/C++, Java, or Python: Bresenham line drawing, Scan-line '
        'region filling, 2D/3D transformations, Line and polygon clipping, Perspective and parallel projection, '
        'Morphing animation, Image manipulation, Image enhancement, Image segmentation.',
    ),
    (
        'CSE 408',
        'Technical Writing and Presentation Skill Development Sessional',
        C.CREDIT_1_50,
        3.0,
        'Fourth',
        'I',
        None,
        None,
        '1.50 Credits, 3 Hours/Week\n\n'
        'Issues of technical writing and effective oral presentation in CSE, Writing styles of definitions, '
        'propositions, theorems and proofs. Preparation of Reports, Research papers, Theses and Books '
        '(Abstract, Preface, Contents, Citation, Bibliography, Index), Book reviews and referee reports. '
        'Writing Tools: LaTeX, Diagram drawing software, Presentation tools.',
    ),
    (
        'CSE 402',
        'Project and Thesis Sessional',
        C.CREDIT_1_50,
        3.0,
        'Fourth',
        'I',
        None,
        None,
        '1.50 Credits, 3 Hours/Week\n\n'
        'Research/Study of problems in Computer Science and Engineering under a department supervisor '
        '(independently or in a group), including proposal approval, research/project execution, detailed '
        'report submission, and presentation of results.',
    ),

    # ------------------------------------------------------------------
    # Level 4 Semester I — Option I (10 courses)
    # ------------------------------------------------------------------
    (
        'CSE 409',
        'Advanced Database Management System',
        C.CREDIT_3_00,
        3.0,
        'Fourth',
        'I',
        'Option I',
        None,
        '3.00 Credits, 3 Hours/Week (Option I)\n\n'
        'Object-oriented databases (Data model, Design, Languages), Object-relational databases (Complex data '
        'types, Querying, Design), Distributed databases (Distribution transparency, Fragment queries, Access '
        'optimization, Distributed transactions, Concurrency control, Reliability), Parallel databases, '
        'Multimedia database systems, Database warehousing and Data mining basics.',
    ),
    (
        'CSE 410',
        'Advanced Database Management System Sessional',
        C.CREDIT_0_75,
        1.5,
        'Fourth',
        'I',
        'Option I',
        None,
        '0.75 Credits, 1.5 Hours/Week (Option I)\n\n'
        'Laboratory works based on CSE 409 (Advanced Database Management System).',
    ),
    (
        'CSE 411',
        'Advanced Algorithm Design',
        C.CREDIT_3_00,
        3.0,
        'Fourth',
        'I',
        'Option I',
        None,
        '3.00 Credits, 3 Hours/Week (Option I)\n\n'
        'Review of NP-Completeness, Randomized Algorithms (Randomized Quicksort, Min-Cut, Las Vegas, Monte Carlo, '
        'Approximation algorithms, FPTAS, LP-based approximation), Amortized Analysis (Aggregate, Accounting, '
        'Potential methods), Online Algorithms (Competitive analysis, Online paging, Marker algorithm), '
        'Bioinformatics Algorithms (Genome sorting), Quantum Computing (Qubits, Gates, Parallelism), '
        'Practical Computing & Heuristics, Parallel/Distributed/Multithreaded Algorithms, Parameterized Algorithms.',
    ),
    (
        'CSE 412',
        'Advanced Algorithm Design Sessional',
        C.CREDIT_0_75,
        1.5,
        'Fourth',
        'I',
        'Option I',
        None,
        '0.75 Credits, 1.5 Hours/Week (Option I)\n\n'
        'Laboratory works based on CSE 411 (Advanced Algorithm Design).',
    ),
    (
        'CSE 413',
        'Management Information System',
        C.CREDIT_3_00,
        3.0,
        'Fourth',
        'I',
        'Option I',
        None,
        '3.00 Credits, 3 Hours/Week (Option I)\n\n'
        'MIS roles and applications, E-Business systems, Managerial levels, CRM, Knowledge Management, Supply '
        'Chain Management, Organizational structure and business strategy, IT Infrastructure, Business '
        'Intelligence and information policy, E-commerce and digital markets, Ethical and social issues '
        '(Cyber laws, Employee monitoring), Decision making and analytics.',
    ),
    (
        'CSE 414',
        'Management Information System Sessional',
        C.CREDIT_0_75,
        1.5,
        'Fourth',
        'I',
        'Option I',
        None,
        '0.75 Credits, 1.5 Hours/Week (Option I)\n\n'
        'Case study on managing projects and topics based on CSE 413 (Management Information System).',
    ),
    (
        'CSE 415',
        'Mobile and Wireless Communication',
        C.CREDIT_3_00,
        3.0,
        'Fourth',
        'I',
        'Option I',
        None,
        '3.00 Credits, 3 Hours/Week (Option I)\n\n'
        'Radio wave propagation for fixed and mobile communication systems, Cellular system design, Large-scale '
        'and small-scale propagation models, Multipath fading, Link budget, Interference and frequency reuse, '
        'Multiple access schemes and system capacity, Trunking and grade of service, Wireless network planning, '
        '2G, 2.5G and 3G cellular architectures, Diversity, Equalization, Interleaving and Smart antennas.',
    ),
    (
        'CSE 416',
        'Mobile and Wireless Communication Sessional',
        C.CREDIT_0_75,
        1.5,
        'Fourth',
        'I',
        'Option I',
        None,
        '0.75 Credits, 1.5 Hours/Week (Option I)\n\n'
        'Laboratory works based on CSE 415 (Mobile and Wireless Communication).',
    ),
    (
        'CSE 417',
        'Communication Engineering',
        C.CREDIT_3_00,
        3.0,
        'Fourth',
        'I',
        'Option I',
        None,
        '3.00 Credits, 3 Hours/Week (Option I)\n\n'
        'Data communications and standards, OSI and TCP/IP models, Analog and digital signals, Transmission '
        'impairments and data rate limits, Digital and analog transmission conversions, Multiplexing and '
        'Spread Spectrum (FDM, WDM, TDM, STDM, DSL, FHSS, DSSS), Guided and unguided media, Circuit and packet '
        'switching, Data link layer (Error detection/correction, Framing, Flow control), Multiple Access '
        '(CSMA, CSMA/CD, CSMA/CA, FDMA, TDMA, CDMA).',
    ),
    (
        'CSE 418',
        'Communication Engineering Sessional',
        C.CREDIT_0_75,
        1.5,
        'Fourth',
        'I',
        'Option I',
        None,
        '0.75 Credits, 1.5 Hours/Week (Option I)\n\n'
        'Laboratory works based on CSE 417 (Communication Engineering).',
    ),

    # ------------------------------------------------------------------
    # Level 4 Semester I — Option II (10 courses)
    # ------------------------------------------------------------------
    (
        'CSE 419',
        'System Analysis and Design',
        C.CREDIT_3_00,
        3.0,
        'Fourth',
        'I',
        'Option II',
        None,
        '3.00 Credits, 3 Hours/Week (Option II)\n\n'
        'System structure, Centralized and distributed systems, Information requirements, Feasibility analysis, '
        'SDLC (Waterfall, Iterative), Logical and physical design, UI design and evaluation, Process and data '
        'modeling, Document flow diagrams, Data Flow Diagrams (DFD), Structure charts, Object modeling, '
        'Real-time system design, Project management, System maintenance, Software reuse, Ethics and Privacy.',
    ),
    (
        'CSE 420',
        'System Analysis and Design Sessional',
        C.CREDIT_0_75,
        1.5,
        'Fourth',
        'I',
        'Option II',
        None,
        '0.75 Credits, 1.5 Hours/Week (Option II)\n\n'
        'Laboratory works based on CSE 419 (System Analysis and Design).',
    ),
    (
        'CSE 421',
        'Software Testing and Quality Assurance',
        C.CREDIT_3_00,
        3.0,
        'Fourth',
        'I',
        'Option II',
        None,
        '3.00 Credits, 3 Hours/Week (Option II)\n\n'
        'SQA concepts and quality models, Software processes and maturity, Total Quality Management, SQA '
        'planning, Verification and validation, Fagan inspections, Software audits. '
        'Software Testing: Testing fundamentals, Coverage criteria, Equivalence class, Value-based, Decision '
        'table, State transition, Statement/Path/Branch/Condition and Data-flow testing, Integration and System '
        'testing, Object-oriented testing, Test automation, Test management, Problem reporting and corrective action.',
    ),
    (
        'CSE 422',
        'Software Testing and Quality Assurance Sessional',
        C.CREDIT_0_75,
        1.5,
        'Fourth',
        'I',
        'Option II',
        None,
        '0.75 Credits, 1.5 Hours/Week (Option II)\n\n'
        'Laboratory works based on CSE 421 (Software Testing and Quality Assurance).',
    ),
    (
        'CSE 423',
        'Graph Theory',
        C.CREDIT_3_00,
        3.0,
        'Fourth',
        'I',
        'Option II',
        None,
        '3.00 Credits, 3 Hours/Week (Option II)\n\n'
        'Fundamental concepts, Paths, Cycles, Components, Degrees, Distances, Cliques, Trees and spanning trees, '
        'Vertex and edge connectivity, Blocks, Menger\'s theorem, Eulerian graphs, Kuratowski\'s theorem, '
        'Planarity, Genus, Crossing number, Vertex and edge coloring, Chromatic number, Five-color theorem, '
        'Four-color conjecture, Digraphs, Tournaments, Network flows, Matching and factorization, Perfect graphs, '
        'Ramsey theory, Forbidden graph theory.',
    ),
    (
        'CSE 424',
        'Graph Theory Sessional',
        C.CREDIT_0_75,
        1.5,
        'Fourth',
        'I',
        'Option II',
        None,
        '0.75 Credits, 1.5 Hours/Week (Option II)\n\n'
        'Laboratory works based on CSE 423 (Graph Theory).',
    ),
    (
        'CSE 425',
        'Cryptography and Network Security',
        C.CREDIT_3_00,
        3.0,
        'Fourth',
        'I',
        'Option II',
        None,
        '3.00 Credits, 3 Hours/Week (Option II)\n\n'
        'Security concepts, Threats, Policies, Risk analysis, CSIRT, Auditing. '
        'Cryptography: Historical ciphers, Symmetric cryptography (AES, RC4, block modes, differential cryptanalysis), '
        'Public-key cryptography (Diffie-Hellman, RSA, ECC), Secure hash functions (SHA), Key management, '
        'Kerberos, PKI, Digital signatures, X.509. '
        'Authentication, Access Control (DAC, RBAC), Internet Security (SSL/TLS, HTTPS, IPv4/IPv6, Wireless), '
        'Database & Cloud Security, DoS/DDoS defense, Trusted OS (Bell-LaPadula), Program security, Malware, '
        'Forensics, Physical security, Legal and ethical issues.',
    ),
    (
        'CSE 426',
        'Cryptography and Network Security Sessional',
        C.CREDIT_0_75,
        1.5,
        'Fourth',
        'I',
        'Option II',
        None,
        '0.75 Credits, 1.5 Hours/Week (Option II)\n\n'
        'Laboratory works based on CSE 425 (Cryptography and Network Security).',
    ),
    (
        'CSE 427',
        'Simulation and Modelling',
        C.CREDIT_3_00,
        3.0,
        'Fourth',
        'I',
        'Option II',
        None,
        '3.00 Credits, 3 Hours/Week (Option II)\n\n'
        'Simulation Modeling Basics: Systems, Models, Classification, Steps in a simulation study. '
        'Discrete-Event & Continuous Simulation: Event-scheduling vs process-interaction, Time-advance '
        'mechanisms, Combined discrete-continuous models, Monte Carlo simulation, Queuing system simulation. '
        'Validation & Analysis: Validation principles, Statistical comparison with real-world observations, '
        'Input modeling, Random number and variate generation, Output analysis, Simulation languages.',
    ),
    (
        'CSE 428',
        'Simulation and Modelling Sessional',
        C.CREDIT_0_75,
        1.5,
        'Fourth',
        'I',
        'Option II',
        None,
        '0.75 Credits, 1.5 Hours/Week (Option II)\n\n'
        'Laboratory works based on CSE 427 (Simulation and Modelling).',
    ),

    # ------------------------------------------------------------------
    # Level 4 Semester II — Core (5 courses)
    # ------------------------------------------------------------------
    (
        'CSE 453',
        'Multimedia System and Animation Techniques',
        C.CREDIT_3_00,
        3.0,
        'Fourth',
        'II',
        None,
        None,
        '3.00 Credits, 3 Hours/Week\n\n'
        'Multimedia: Coding and compression standards (RLC, Entropy, Arithmetic, PCM, DPCM, JPEG, MPEG, H.264), '
        'Architecture, Real-time OS issues, Multimedia databases (indexing, storage, disk scheduling), '
        'Networking (QoS, Resource reservation, Multicasting, Session control), Security (Digital watermarking, '
        'Partial encryption), Applications (Conferencing, VoD, VoIP). '
        'Animation: Classic and non-traditional animation (Stop motion, Cut-paper, Drawing), Interactive media, '
        'Sound design and synchronization, Computer animation (Modeling, Motion, Transformations, Lighting, '
        'Texturing, 3D animation, Special effects, Motion graphics).',
    ),
    (
        'CSE 454',
        'Multimedia System and Animation Techniques Sessional',
        C.CREDIT_0_75,
        1.5,
        'Fourth',
        'II',
        None,
        None,
        '0.75 Credits, 1.5 Hours/Week\n\n'
        'Laboratory works based on CSE 453 (Multimedia System and Animation Techniques).',
    ),
    (
        'CSE 455',
        'Computer Ethics and Cyber Law',
        C.CREDIT_2_00,
        2.0,
        'Fourth',
        'II',
        None,
        None,
        '2.00 Credits, 2 Hours/Week\n\n'
        'Privacy (Threats, Technical protection, Policies), Communications and cryptography, Accountability, '
        'Liability and professionalism, Freedom of speech (Censorship, Filters, Anonymity, Spam), '
        'Intellectual property (Copyright, Fair use, Patents, Trade secrets, Piracy, DMCA, Free software), '
        'Computer crime (Hacking, Scams, Fraud, Viruses, Civil liberties), Computers in the workplace '
        '(Telecommuting, Employee monitoring, Email privacy), Societal issues and Professional code of practice.',
    ),
    (
        'MGT 405',
        'Industrial Management',
        C.CREDIT_3_00,
        3.0,
        'Fourth',
        'II',
        None,
        'MANAGEMENT',
        '3.00 Credits, 3 Hours/Week\n\n'
        'Business System, Organization and Environment, Social responsibility and business ethics, '
        'Management functions, roles and levels, Organizing (Departmentalization, Span of control, Job design, '
        'Authority and delegation), Industrial Engineering objectives and techniques, Productivity measurement '
        'and improvement, Linear Programming applications in business, Break-Even Analysis, Network Analysis '
        '(PERT and CPM).',
    ),
    (
        'CSE 452',
        'Project and Thesis Sessional',
        C.CREDIT_3_00,
        6.0,
        'Fourth',
        'II',
        None,
        None,
        '3.00 Credits, 6 Hours/Week\n\n'
        'Continuation and completion of Research/Project work in Computer Science and Engineering under a '
        'department supervisor, culminating in a detailed thesis/project report and final presentation.',
    ),

    # ------------------------------------------------------------------
    # Level 4 Semester II — Option III (10 courses)
    # ------------------------------------------------------------------
    (
        'CSE 459',
        'Data Mining and Warehousing',
        C.CREDIT_3_00,
        3.0,
        'Fourth',
        'II',
        'Option III',
        None,
        '3.00 Credits, 3 Hours/Week (Option III)\n\n'
        'Data Warehousing: Operational DB vs DW, Multi-tiered architecture, Enterprise warehouse, Data mart, '
        'Data cube and OLAP (Star, Snowflake, Fact constellations, Roll-up, Slice and dice). '
        'Mining Frequent Patterns: Market basket analysis, Apriori algorithm, FP-growth, Vertical data format, '
        'Closed and maximal frequent itemsets, Data streams. '
        'Association Rules & Correlation: Rule generation, Lift, Chi-square, all_conf, max_conf, cosine, Kulc. '
        'Sequential Pattern Mining: GSP, SPADE, PrefixSpan, Biological, Web access and Time-series databases.',
    ),
    (
        'CSE 460',
        'Data Mining and Warehousing Sessional',
        C.CREDIT_0_75,
        1.5,
        'Fourth',
        'II',
        'Option III',
        None,
        '0.75 Credits, 1.5 Hours/Week (Option III)\n\n'
        'Laboratory works based on CSE 459 (Data Mining and Warehousing).',
    ),
    (
        'CSE 461',
        'Cloud Computing',
        C.CREDIT_3_00,
        3.0,
        'Fourth',
        'II',
        'Option III',
        None,
        '3.00 Credits, 3 Hours/Week (Option III)\n\n'
        'Introduction & Cloud Models: IaaS, PaaS, SaaS, XaaS; Public, Private and Hybrid clouds, Cloud OS and '
        'platforms, Cloud architectures, Cloud brokers, Federated clouds. '
        'VM Resource Provisioning: Static and dynamic provisioning, HARMONY architecture, Capacity provisioning. '
        'Scalability, Fault Tolerance & Power Management: Energy optimization, QoS, Data center power management. '
        'Virtualization & Security: VMware ESX memory management, Cloud security and privacy. '
        'Mobile Cloud Computing: Architecture, Code partitioning, Code offloading, VM migration.',
    ),
    (
        'CSE 462',
        'Cloud Computing Sessional',
        C.CREDIT_0_75,
        1.5,
        'Fourth',
        'II',
        'Option III',
        None,
        '0.75 Credits, 1.5 Hours/Week (Option III)\n\n'
        'Laboratory works based on CSE 461 (Cloud Computing).',
    ),
    (
        'CSE 463',
        'VLSI Design',
        C.CREDIT_3_00,
        3.0,
        'Fourth',
        'II',
        'Option III',
        None,
        '3.00 Credits, 3 Hours/Week (Option III)\n\n'
        'Current State of VLSI, MOS Technology (nMOS, pMOS, CMOS fabrication), Design Approaches (Stick '
        'diagrams, Design rules, Layout, Double-metal MOS), Delay Analysis (Inverter, Sequential and '
        'combinational circuits), Design Automation (Layout, Placement, Routing, Silicon compilation), '
        'Switch Logic (Pass transistors, Transmission gates), Gate Logic (CMOS, BiCMOS, Parity generator, '
        'Multiplexers), Registers, Counters, 1T/3T DRAM cells, High-level synthesis, Logic synthesis, '
        'VLSI testing (Stuck-at faults, PLA testing), Introduction to FPGA.',
    ),
    (
        'CSE 464',
        'VLSI Design Sessional',
        C.CREDIT_0_75,
        1.5,
        'Fourth',
        'II',
        'Option III',
        None,
        '0.75 Credits, 1.5 Hours/Week (Option III)\n\n'
        'Laboratory works based on CSE 463 (VLSI Design).',
    ),
    (
        'CSE 465',
        'Digital System Design',
        C.CREDIT_3_00,
        3.0,
        'Fourth',
        'II',
        'Option III',
        None,
        '3.00 Credits, 3 Hours/Week (Option III)\n\n'
        'Design using TTL, ECL and CMOS components, Design of memory subsystem using SRAM and DRAM, Design of '
        'computer components (ALU, memory, hardwired and microprogrammed control unit), Microprocessor-based '
        'designs, Computer bus standards, Special purpose controllers, Real-time systems, Use of VHDL in design.',
    ),
    (
        'CSE 466',
        'Digital System Design Sessional',
        C.CREDIT_0_75,
        1.5,
        'Fourth',
        'II',
        'Option III',
        None,
        '0.75 Credits, 1.5 Hours/Week (Option III)\n\n'
        'Laboratory works based on CSE 465 (Digital System Design).',
    ),
    (
        'CSE 467',
        'Parallel and Distributed System',
        C.CREDIT_3_00,
        3.0,
        'Fourth',
        'II',
        'Option III',
        None,
        '3.00 Credits, 3 Hours/Week (Option III)\n\n'
        'Distributed System Models (HPC, Grid, Cloud, Many-core, Many-task), Programming Systems (Processes, '
        'Threads, MapReduce, Workflow systems, Virtualization), Distributed Storage and File Systems (DHTs), '
        'Consistency and Replication models, Fault Tolerance (Byzantine failure, k-fault tolerance), Scheduling '
        'and tools (CUDA, Swift, Globus, AWS, OpenStack, Cilk, MPICH, OpenMP, Hadoop, FUSE), Parallel '
        'Architectures and I/O, Multithreaded & GPU programming, MPI, Load balancing, Memory hierarchies.',
    ),
    (
        'CSE 468',
        'Parallel and Distributed System Sessional',
        C.CREDIT_0_75,
        1.5,
        'Fourth',
        'II',
        'Option III',
        None,
        '0.75 Credits, 1.5 Hours/Week (Option III)\n\n'
        'Laboratory works based on CSE 467 (Parallel and Distributed System).',
    ),

    # ------------------------------------------------------------------
    # Level 4 Semester II — Option IV (10 courses)
    # ------------------------------------------------------------------
    (
        'CSE 469',
        'Machine Learning and Pattern Recognition',
        C.CREDIT_3_00,
        3.0,
        'Fourth',
        'II',
        'Option IV',
        None,
        '3.00 Credits, 3 Hours/Week (Option IV)\n\n'
        'Machine Learning: Regression (Linear, Logistic), Supervised & unsupervised classification, Neural '
        'networks, Support Vector Machines (SVM), Decision trees, Rule-based and instance-based learning, '
        'Reinforcement learning, Ensemble learning, Negative correlation learning, Evolutionary and Genetic '
        'algorithms, Bias-variance tradeoff. '
        'Pattern Recognition: Statistical and neural PR, Bayesian decision theory, Linear and nonlinear '
        'classifiers, Parametric and non-parametric estimation, Template matching, Markov models, HMMs, '
        'Syntactic PR, Clustering algorithms, Principal Component Analysis (PCA).',
    ),
    (
        'CSE 470',
        'Machine Learning and Pattern Recognition Sessional',
        C.CREDIT_0_75,
        1.5,
        'Fourth',
        'II',
        'Option IV',
        None,
        '0.75 Credits, 1.5 Hours/Week (Option IV)\n\n'
        'Laboratory works based on CSE 469 (Machine Learning and Pattern Recognition).',
    ),
    (
        'CSE 471',
        'Natural Language Processing',
        C.CREDIT_3_00,
        3.0,
        'Fourth',
        'II',
        'Option IV',
        None,
        '3.00 Credits, 3 Hours/Week (Option IV)\n\n'
        'Words: Regular expressions and automata, Words and transducers, N-Grams, Parts-of-Speech (POS) '
        'tagging, Hidden Markov and Maximum entropy models. '
        'Syntax: Formal grammars, Syntactic parsing, Statistical parsing, Features and unification. '
        'Semantics and Pragmatics: Representation of meaning, Computational and lexical semantics, '
        'Computational discourse. '
        'Applications: Information extraction, Question answering and summarization, Dialogue and '
        'conversational agents, Machine translation.',
    ),
    (
        'CSE 472',
        'Natural Language Processing Sessional',
        C.CREDIT_0_75,
        1.5,
        'Fourth',
        'II',
        'Option IV',
        None,
        '0.75 Credits, 1.5 Hours/Week (Option IV)\n\n'
        'Laboratory works based on CSE 471 (Natural Language Processing).',
    ),
    (
        'CSE 473',
        'Human and Computer Interaction',
        C.CREDIT_3_00,
        3.0,
        'Fourth',
        'II',
        'Option IV',
        None,
        '3.00 Credits, 3 Hours/Week (Option IV)\n\n'
        'User Interface Development: Iterative design, Rapid and low-fidelity prototyping, Comparative '
        'evaluation, Heuristic evaluation. '
        'UI Design Models: System, Interface and User models. '
        'Usability & Accessibility: Consistency, Learnability, Efficiency, Ergonomics, Assistive technology, '
        'Universal design, Accessibility APIs. '
        'Internationalization and Localization, User Research Methods (Experiments, Field studies, Surveys), '
        'Multimodal Signal Processing (Emotion recognition via speech, gestures and facial expressions).',
    ),
    (
        'CSE 474',
        'Human and Computer Interaction Sessional',
        C.CREDIT_0_75,
        1.5,
        'Fourth',
        'II',
        'Option IV',
        None,
        '0.75 Credits, 1.5 Hours/Week (Option IV)\n\n'
        'Laboratory works based on CSE 473 (Human and Computer Interaction).',
    ),
    (
        'CSE 475',
        'Robotics',
        C.CREDIT_3_00,
        3.0,
        'Fourth',
        'II',
        'Option IV',
        None,
        '3.00 Credits, 3 Hours/Week (Option IV)\n\n'
        'Introduction: Robot types, Robotics and AI, Automation and autonomy architectures. '
        'Robot Hardware: Sensors, Effectors. '
        'Robotic Mapping: Localization, Monte Carlo localization, Multi-object localization. '
        'Robotic Navigation and Locomotion: Motion planning, Dynamics and Control. '
        'Human-Robot Interaction: Natural language learning. '
        'Multi-Agents: Tasks and teams.',
    ),
    (
        'CSE 476',
        'Robotics Sessional',
        C.CREDIT_0_75,
        1.5,
        'Fourth',
        'II',
        'Option IV',
        None,
        '0.75 Credits, 1.5 Hours/Week (Option IV)\n\n'
        'Laboratory works based on CSE 475 (Robotics).',
    ),
    (
        'CSE 477',
        'Bioinformatics',
        C.CREDIT_3_00,
        3.0,
        'Fourth',
        'II',
        'Option IV',
        None,
        '3.00 Credits, 3 Hours/Week (Option IV)\n\n'
        'Cell Concept, Cell Division, Nucleic Acids (DNA/RNA), Proteins, Central dogma, Genetic code, '
        'Genetics (Mendel\'s laws, Chromatin, Introns/exons, lac operon, Recombination, Mutations). '
        'Introduction to Bioinformatics & Human Genome Project. '
        'Sequence Alignment: Dynamic programming, Global vs local, Scoring matrices, BLAST, Multiple sequence '
        'and genome alignment. '
        'Hidden Markov Models (Viterbi, Forward/Backward), Phylogenetic Trees (Distance, Parsimony, Bootstrap, '
        'Maximum likelihood), Regulatory elements (Gibbs sampling), Microarray data analysis, Pi Calculus and '
        'Gillespie algorithm.',
    ),
    (
        'CSE 478',
        'Bioinformatics Sessional',
        C.CREDIT_0_75,
        1.5,
        'Fourth',
        'II',
        'Option IV',
        None,
        '0.75 Credits, 1.5 Hours/Week (Option IV)\n\n'
        'Laboratory works based on CSE 477 (Bioinformatics).',
    ),
]


def course_faculty(dept_override: str | None) -> str:
    if not dept_override:
        return FACULTY
    if dept_override == 'ELECTRONICS_AND_COMMUNICATION_ENGINEERING':
        return FACULTY
    return faculty_for_department(dept_override)


def course_department(dept_override: str | None) -> str:
    return dept_override or DEPARTMENT
