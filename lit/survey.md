Systematic Review

Metaheuristic Optimization of the SDN Controller Placement Problem: A
Systematic Literature Review Addressing Smart Grid Requirements Title

Ammar Abdulateef Hadi ^1,\ 2,^ \*, Mohd Ezanee Rusli ^1,\ 3^ and Salman
Yussof ^1,\ 3^

+-----------------------------------------------------------------------+
| Academic Editor: Firstname Lastname                                   |
|                                                                       |
| Received: date                                                        |
|                                                                       |
| Revised: date                                                         |
|                                                                       |
| Accepted: date                                                        |
|                                                                       |
| Published: date                                                       |
|                                                                       |
| **Copyright:** © 2026 by the authors. Submitted for possible open     |
| access publication under the terms and conditions of the [Creative    |
| Commons Attribution (CC BY)                                           |
| license](https://creativecommons.org/licenses/by/4.0/).               |
+=======================================================================+
+-----------------------------------------------------------------------+

^1^ College of Computing and Informatics, Universiti Tenaga Nasional,
Kajang, Selangor 43000, Malaysia; <ezanee@uniten.edu.my>

^2^ Scientific Research Commission, Baghdad, Iraq;
<ammar.a.hadi@src.edu.iq>

^3^ Institute of Informatics and Computing in Energy, Universiti Tenaga
Nasional, Kajang, Selangor 43000, Malaysia; <salman@uniten.edu.my>

**\*** Correspondence: <ammar.a.hadi@src.edu.iq>;

**Abstract**

This paper presents a Systematic Literature Review (SLR) on
metaheuristic optimisation strategies for the Controller Placement
Problem (CPP) in Software-Defined Networking (SDN), with particular
attention to smart grid (SG) deployment environments. SDN separates the
control and data planes to centralise network intelligence within
dedicated controllers, making the number, location, and switch
assignments of controllers critical determinants of propagation latency,
control-plane load balancing, and fault resilience. In SG environments,
suboptimal placement can impair the coordination of protection relays
and distributed energy resources, introduce communication delays, and
directly threaten grid operational continuity. Because CPP is NP-hard
and exact solvers become computationally intractable at real deployment
scales, metaheuristic algorithms, including genetic algorithms (GA),
particle swarm optimisation (PSO), ant colony optimisation (ACO), and
their hybrids, have emerged as the dominant approach. Increasingly,
these techniques are combined with reinforcement and deep learning to
enable adaptive, context-aware placement in dynamic networks. Following
the PICOC framework and Kitchenham\'s SLR procedure, this review
synthesises 57 peer-reviewed journal articles retrieved from six major
databases covering the period 2018--2026. The analysis addresses four
research dimensions: metaheuristic algorithm development, SDN
performance objectives, dynamic and distributed placement strategies,
and SG-specific applications. The findings show that hybrid frameworks
consistently outperform standalone methods, that simulation-based
evaluation dominates the literature, and that SG-specific contributions
remain critically underrepresented. The review concludes with a
five-item research agenda covering empirical validation, SG-specific
formulations, benchmarking standards, correlated failure modelling, and
security integration to guide the development of robust, operationally
validated controller placement solutions for next-generation energy
infrastructure.

**Keywords:** software-defined networking (SDN); controller placement
problem (CPP); smart grid (SG); particle swarm optimization (PSO);
genetic algorithm (GA); ant colony optimization (ACO)

1.  Introduction

The increasing complexity of modern communication networks has
accelerated the adoption of programmable networking paradigms,
particularly SDN, to meet the stringent requirements of
latency-sensitive and high-availability applications \[1\]. Within this
context, the CPP has gained relevance as SDN deployments scale to
encompass SG infrastructures, industrial control systems, and
large-scale distributed environments \[2, 3\]. SDN separates the control
plane from the data plane, concentrating network intelligence in
dedicated controllers and exposing it to applications via programmable
interfaces \[1\]. The practical consequence is that every forwarding
decision, topology update, and failure response depends on communication
between switches and their assigned controllers. The placement of
controllers, their number, the nodes they occupy, and the assignment of
switches to controllers determine the latency of control decisions, the
distribution of computational load across the control plane, and the
network\'s capacity to continue operating when a controller fails \[1\].
The convergence of hybrid metaheuristic frameworks, deep reinforcement
learning-based placement methods, multi-controller SDN architectures,
and the accelerating integration of SDN into SG communication
infrastructure over the last 10 years makes a unified synthesis of
controller placement strategies particularly timely. This study aims to
systematically analyse metaheuristic optimisation strategies for CPP in
SDN, addressing how such techniques are evaluated, which performance
objectives they target, and how hybrid and adaptive frameworks support
multi-objective optimisation.

SDN has a three-layer architecture (see Figure 1). The infrastructure
layer includes physical devices that handle traffic based on rules via
the southbound interface. The control layer contains SDN controllers
that maintain a network view, decide on routing and resource allocation,
and program flow rules into data-plane devices. The application layer
links network services, such as fault monitoring, traffic management,
and placement, to controllers via the northbound interface. The
controller layer\'s central role makes controller placement, number, and
interconnection crucial, as they affect control-command latency, load
distribution, and network resilience during failures.

![](media/image1.png){width="3.6161023622047246in" height="3.4in"}

**Figure 1.** SDN three-layer architecture

CPP is NP-hard in its general form. Its search space grows
combinatorially with network size, and objectives such as latency, load
balancing, deployment cost, and fault coverage often conflict, making
single-objective approaches insufficient. The fitness landscape is
non-convex, multimodal, and discontinuous. Exact solutions, such as
those from Integer Linear Programming (ILP), can find optimal solutions
for small networks but become computationally infeasible for large-scale
SDN deployments \[4\]. Consequently, metaheuristic algorithms such as
GA, PSO, ACO, and their hybrid variants have become the primary methods
for solving CPP \[4-6\]. Instead of exhaustive search, these algorithms
intelligently sample the solution space using population-based methods,
efficiently finding near-optimal solutions across various network sizes.
Their ability to handle multiple objectives simultaneously makes them
well-suited for SDN environments where latency, fault tolerance,
deployment cost, and load balancing must be managed simultaneously.
However, issues such as premature convergence, parameter sensitivity,
and limited adaptation to real-time network changes continue to inspire
new research efforts.

The risks are especially high in SG environments. Modern electricity
grids incorporate geographically dispersed energy sources, such as solar
panels and wind turbines, along with battery storage and protection
relays. Their coordination relies on continuous, low-latency
communication between field devices and control systems. SDN is
increasingly used here due to its programmability and centralized
visibility \[2, 3\], but poor controller placement can lead to
communication delays, uneven control loads, and lower fault resilience.
These issues threaten grid stability and the reliability of physical
infrastructure, not just network performance. Therefore, developing
placement strategies that are adaptive and robust is essential for
next-generation energy infrastructure, moving beyond mere theoretical
concerns. Although research on metaheuristic CPP has increased since
2018, highlighting hybrid algorithms, deep reinforcement learning for
adaptive placement, and multi-objective frameworks, no comprehensive
review has yet systematically examined this body of work. Such a review
would map methodological patterns to specific research questions and
evaluate implications for SG deployments. Existing surveys tend to focus
on individual optimisation aspects, such as a single algorithm or a
specific SDN performance goal \[7-9\], but they lack the cross-thematic
analysis needed to identify significant gaps that affect operational
deployment.

This paper fills that gap with a systematic literature review that
follows Kitchenham\'s \[10\] structured methodology and employs the
PICOC framework \[11\] to develop the search strategy. The search
included six major academic databases: Elsevier, Springer, IEEE Xplore,
Wiley, MDPI, and HINDAWI, and focused on peer-reviewed journal articles
published from 2018 to 2026. Starting with an initial pool of 576
records, 57 primary research articles were selected through a
three-stage screening process. These were then synthesized to address
four research questions related to metaheuristic algorithm development,
SDN performance optimization, dynamic and distributed placement
strategies, and specific applications in SG. The review\'s main
contributions are outlined in the distinctive contribution subsection
below. Briefly, they include a comprehensive synthesis of metaheuristic
CPP methods, a structured thematic analysis across five dimensions, the
identification of five SG application areas where CPP quality directly
affects operational outcomes, and a structured research agenda grounded
in evidence from all 57 reviewed articles.

Unlike existing surveys on SDN controller placement that examine
individual optimization issues separately, this work offers a
comprehensive, systematic analysis of metaheuristic CPP methods,
load-balancing strategies, fault-tolerance mechanisms, and dynamic
placement approaches. It explicitly considers SG operational constraints
and the role of AI and machine learning across various architectural and
deployment scenarios. Unlike prior surveys that focus narrowly on a
single algorithm type, such as evolutionary computation in network
optimization \[7, 8\], or on one performance goal like latency reduction
or load balancing \[9\], this review combines five thematic areas into a
single analytical framework covering 57 primary studies published from
2018 to 2026. This integrated approach enables cross-theme comparisons,
structured evaluation of how CPP research aligns with the operational
needs of SG communication infrastructure, and clearer identification of
gaps between current capabilities and the performance levels required
for IEC 61850-compliant substation networks and large-scale energy
resource deployments. The main contributions are: (1) a comprehensive
synthesis of metaheuristic CPP methods, including GA, PSO, ACO, hybrid
models, and deep reinforcement learning, tested against all SDN
performance objectives; (2) a structured analysis of load balancing,
fault tolerance, and dynamic placement in multi-controller SDN
architectures; (3) the first systematic consideration of IEC 61850
timing standards as a strict CPP constraint in SG contexts; and (4) a
detailed research agenda highlighting open gaps from evidence in all 57
reviewed articles, offering practical guidance for researchers and
practitioners aiming to develop controller placement strategies for
next-generation SDN-managed energy systems.

The remainder of the paper is organised as follows. Section 2 describes
the systematic review methodology, including the search strategy, study
selection process, and data extraction procedure. Section 3 presents the
findings across the four research questions. Section 4 discusses the
implications of those findings. Section 5 identifies challenges and
future directions. Section 6 addresses threats to validity. Section 7
concludes.

2.  Materials and Methods

This review follows the structured SLR procedure established by
Kitchenham \[10\], encompassing research question formulation, search
protocol design, study selection, and systematic data extraction. Search
strategy and eligibility criteria were developed using the PICOC
framework \[11\], which defines the Population, Intervention,
Comparison, Outcome, and Context of the review and ensures that the
scope is neither too broad to admit irrelevant material nor too narrow
to exclude substantive contributions. The SLR approach was chosen
because it offers a transparent, reproducible, evidence-based method for
synthesizing a defined body of literature, suited not only to
cataloguing completed work but also to revealing methodological trends
and surfacing gaps that warrant further investigation. Four research
questions structure the review, addressing the development of
metaheuristic algorithms, SDN performance optimization, dynamic and
distributed placement strategies in SG environments, and open research
directions. The methodology proceeds through five consecutive stages:
formulating the search strategy, executing searches across six academic
databases, applying predefined inclusion and exclusion criteria,
screening titles and abstracts, and conducting a full-text review of
candidate articles.

1.  Research Objective

This study, through a systematic literature review, aims to identify the
principal metaheuristic optimization techniques applied to CPP in SDN
and to evaluate their effectiveness across key performance dimensions.
Specifically, the review examines how metaheuristic approaches address
propagation latency, control-plane scalability, and fault resilience;
analyses the dynamic and distributed placement strategies proposed to
enhance SDN adaptability in SG environments; and identifies persistent
research gaps that should inform future work on CPP optimization for
next-generation latency-sensitive deployments.

2.  Research Questions (RQ)

Four research questions were formulated to guide data extraction and
thematic synthesis, and to identify gaps and trends in metaheuristic
optimization for CPP in SDN, with reference to SG applications. The RQ
are as follows:

-   RQ1: What are the most significant developments in metaheuristic
    optimization methods for CPP in SDN?

-   RQ2: How do metaheuristic approaches address key SDN performance
    objectives, including switch-to-controller latency, load balancing,
    deployment cost, and network resilience?

-   RQ3: What dynamic and distributed placement strategies have been
    proposed to improve SDN adaptability in SG environments?

-   RQ4: What are the research gaps and future directions in
    metaheuristic CPP optimization, particularly for SGs?

RQ1 surveys current metaheuristics for CPP, highlighting GA, PSO, ACO,
their hybrids, and recent progress in solution quality, convergence, and
network scale. RQ2 evaluates these methods on four main objectives:
reducing switch-to-controller latency, balancing load, controlling
costs, and ensuring resilience against controller failures. RQ3 explores
how dynamic, distributed placement enhances SDN scalability and
responsiveness in SGs, where energy resource diversity and real-time
grid monitoring demand strict control. RQ4 identifies gaps in current
research and proposes a structured agenda focused on hybrid algorithms,
real-time adaptive methods, and the integration of security and privacy.

1.  Search Protocol

The search covered six major databases: Elsevier, Springer, IEEE Xplore,
Wiley, MDPI, and HINDAWI, selected for their focus on computer
networking, distributed systems, and optimization research. Key terms
from the PICOC components were compiled to maximize retrieval. Thematic
and contextual qualifiers targeted four CPP evaluation objectives:
latency, load balancing, cost, and resilience. Terms within each concept
group were joined by OR; AND connected the groups to retrieve papers on
core topics while excluding others. The master Boolean query, with minor
syntax adaptations, was used across all platforms.

(\"Controller Placement Problem\" OR \"Controller Placement\" OR
\"CPP\") AND (\"Software-Defined Networking\" OR \"SDN\" OR \"Software
Defined Network\") AND (\"Metaheuristic\" OR \"Genetic Algorithm\" OR
\"Particle Swarm Optimization\" OR \"Ant Colony Optimization\" OR
\"Evolutionary Algorithm\" OR \"Swarm Intelligence\") AND
(\"Switch-to-Controller Latency\" OR \"Propagation Delay\" OR \"Control
Latency\" OR \"Load Balancing\" OR \"Controller Load\" OR \"Deployment
Cost\" OR \"Installation Cost\" OR \"Network Resilience\" OR \"Fault
Tolerance\" OR \"Reliability\") AND (\"Smart Grid\" OR \"Smart Grids\"
OR \"SG\" OR \"Energy Network\" OR \"Distributed Energy Resources\" OR
\"DER\")

Table 1 presents the full string decomposed by category.

**Table 1.** Search string structure.

  -----------------------------------------------------------------------
  Category             Terms
  -------------------- --------------------------------------------------
  Core problem         (\"Controller Placement Problem\" OR \"Controller
                       Placement\" OR \"CPP\")

  Network paradigm     (\"Software-Defined Networking\" OR \"SDN\" OR
                       \"Software Defined Network\")

  Optimization         (\"Metaheuristic\" OR \"Genetic Algorithm\" OR
  techniques           \"Particle Swarm Optimization\" OR \"Ant Colony
                       Optimization\" OR \"Evolutionary Algorithm\" OR
                       \"Swarm Intelligence\")

  Performance          (\"Switch-to-Controller Latency\" OR \"Propagation
  objectives           Delay\" OR \"Control Latency\" OR \"Load
                       Balancing\" OR \"Controller Load\" OR \"Deployment
                       Cost\" OR \"Installation Cost\" OR \"Network
                       Resilience\" OR \"Fault Tolerance\" OR
                       \"Reliability\")

  Application context  (\"Smart Grid\" OR \"Smart Grids\" OR \"SG\" OR
                       \"Energy Network\" OR \"Distributed Energy
                       Resources\" OR \"DER\")

  Final Boolean        (Core problem) AND (Network paradigm) AND
  expression           (Optimization techniques) AND (Performance
                       objectives) AND (Application context)
  -----------------------------------------------------------------------

After applying the master Boolean query across six databases, 576
records were initially identified: Elsevier (132), Springer (98), IEEE
Xplore (87), Wiley (63), MDPI (112), and HINDAWI (84). Duplicate records
were removed before screening, reducing the pool to 220 unique articles.
Each remaining record was assessed against the inclusion and exclusion
criteria in Table 2 through title, abstract, and keyword screening; any
article meeting a single exclusion criterion was removed. Records
outside 2018--2026, conference abstracts, book chapters, early-access
articles, survey and review papers, and out-of-scope studies were also
excluded at this stage. A full-text assessment of the remaining
candidates against all six inclusion criteria yielded 57 peer-reviewed
primary research articles. The venue, Scopus score, and specific
inclusion criteria for each article are provided in Table 2.

**Table 2.** Inclusion and exclusion criteria.

  -----------------------------------------------------------------------------
  **Status**   **Criteria**                   **Justification**
  ------------ ------------------------------ ---------------------------------
  Included     Peer-reviewed articles using   These studies form the main
               metaheuristics (GA, PSO, ACO,  corpus of the review and directly
               hybrids) for CPP in SDN.       address the primary optimization
                                              issue.

  Included     Articles on CPP optimization   Expand coverage beyond
               in various SDN topologies and  single-topology evaluations to
               scales                         enable comparison of placement
                                              strategies across various network
                                              environments.

  Included     Articles on                    These four objectives outline the
               switch-to-controller latency,  performance aspects examined in
               load balancing, deployment     RQ2 and should be reflected
               costs, or network resilience   throughout the corpus.
               as CPP performance goals       

  Included     Articles on fault tolerance    Captures the network resilience
               and reliability in SDN         aspect of CPP, distinct from
               controller placement,          general fault tolerance, and
               including backup placement and informs RQ2 and RQ3.
               failure recovery strategies.   

  Included     Articles on dynamic or         Addresses RQ3 directly and
               distributed placement          captures suitable placement
               strategies for adaptive,       solutions for operational
               scalable SDN operation.        variability in both real-world
                                              and SG deployments.

  Included     Articles applying              Provides insight into controller
               game-theoretic models to       placement dependencies in
               multi-controller placement in  distributed control-plane
               SDN                            architectures.

  Included     Articles published between     Ensures the literature is
               2018 and 2026                  current, relevant, and captures
                                              the peak of metaheuristic CPP
                                              research.

  Excluded     Articles that do not address   Studies outside this scope don\'t
               metaheuristic optimization of  address any of the four research
               CPP in SDN                     questions.

  Excluded     Book chapters and conference   These publication types lack
               abstracts                      peer-review standard for
                                              systematic review inclusion.

  Excluded     Early access articles          Early access versions may change
                                              before publication and shouldn\'t
                                              be cited as final.

  Excluded     Articles published before 2018 Pre-2018 literature predates
                                              hybrid metaheuristics and the
                                              SG-specific CPP research focus of
                                              this review.
  -----------------------------------------------------------------------------

2.  Study Selection

Study selection followed a three-stage sequential process: preliminary
screening, abstract-level assessment, and full-text review. The
predefined inclusion and exclusion criteria in Table 2 served as the
decision criteria at each stage. A record advanced to the next stage
only if it satisfied all applicable inclusion criteria and met none of
the exclusion criteria. In the first stage, the 576 records retrieved
from the six databases were deduplicated. Records appearing in more than
one database were identified by cross-referencing titles, authors, and
publication years, and a single instance was retained for each. This
reduced the pool to 220 unique articles for abstract-level screening.

In the second stage, 220 records were screened for titles, abstracts,
and keywords to determine whether they addressed CPP in SDN using a
metaheuristic optimization technique. Records were excluded if they
involved a different network paradigm, applied optimization to problems
other than controller placement, were surveys or reviews, or fell
outside 2018--2026. Conference abstracts, book chapters, and
early-access articles were also removed. Each exclusion was documented
in Table 2 to ensure reproducibility. The third stage involved a
full-text review of all articles passing the abstract screening.
Articles were read in full and assessed against six criteria. Only
articles with original algorithmic or empirical contributions to CPP
optimization, reporting results on at least one of four performance
objectives (switch-to-controller latency, load balancing, deployment
cost, or network resilience), and published in peer-reviewed journals
were retained. Articles that seemed relevant in the abstract but, upon
full review, addressed a related problem without directly solving CPP or
lacking methodological accuracy were excluded, with reasons recorded.
This process resulted in 57 peer-reviewed research articles. The
distribution across six inclusion criteria, venue, and Scopus indicators
is shown in Table 3. The full selection process, across three stages, is
shown in the PRISMA flow diagram in Figure 2.

> ![](media/image2.png){width="4.357423447069117in" height="5.0in"}

**Figure 2.** PRISMA flow diagram of article identification, screening,
and inclusion.

3.  Classification of Primary and Secondary Studies

All 57 studies are primary research articles focusing on algorithmic
contributions, empirical evaluations, or analytical frameworks for CPP
optimization in SDN. No secondary studies were included, as they lack
original results and do not inform metaheuristic performance. This
aligns with Table 2, which requires articles to propose and evaluate
specific CPP solutions. All data, comparisons, and findings are from
primary sources: (i) switch-to-controller latency, load balancing, cost,
and risk are based on experiments; (ii) metaheuristic analysis includes
only original proposals; (iii) Table 3\'s categories reflect primary
contributions; and (iv) no secondary studies fill data gaps. When
surveys are cited, it's specified that they do not evidence algorithm
performance or CPP outcomes.

**Table 3.** Articles selected in the SLR with venue quality indicators
and screening decisions.

  -------------------------------------------------------------------------------------
  Ref      Title                             Venue                Criteria   Quality
  -------- --------------------------------- -------------------- ---------- ----------
  \[4\]    Multi-criteria analysis of the    Computer             IC1, IC2   91%
           CPP in SDN                        Communications                  (Scopus)

  \[5\]    Heuristic approaches for the      Trans. on Emerging   IC1, IC2,  79%
           reliable SDN controller placement Telecom.             IC4        (Scopus)
           problem                           Technologies                    

  \[6\]    Optimal controller placement in   Applied Intelligence IC1, IC2   89%
           large-scale SDN based on modified                                 (Scopus)
           NSGA-II                                                           

  \[12\]   Controller placement in SDN       Mobile Networks and  IC1, IC2   82%
           multihop wireless networks:       Applications                    (Scopus)
           GA-based approximation                                            

  \[13\]   A fault-tolerance                 Int. Journal of      IC1, IC4   75%
           metaheuristic-based scheme for    Communication                   (Scopus)
           CPP in wireless SDN               Systems                         

  \[14\]   Adapted NSGA-III with a           IEEE Open Journal of IC1, IC2   88%
           repair-based operator for CPP in  the Comm. Society               (Scopus)
           SD-WAN                                                            

  \[15\]   A scalable approach to SDN        IEEE Trans. on       IC2, IC5   94%
           control plane management: high    Network and Service             (Scopus)
           utilization with low latency      Management                      

  \[16\]   Quantum particle swarm            Computers and        IC1, IC2   88%
           optimization for CPP in SDN       Electrical                      (Scopus)
                                             Engineering                     

  \[17\]   Genetic algorithms with variant   Symmetry (MDPI)      IC1, IC2   72%
           PSO-based mutation for controller                                 (Scopus)
           placement in SDN                                                  

  \[18\]   Multi-controller placement        Computers (MDPI)     IC1, IC2,  74%
           optimization in SDN by a hybrid                        IC5        (Scopus)
           HSA-PSO algorithm                                                 

  \[19\]   A controller placement algorithm  Int. Journal of      IC1, IC2   65%
           using ant colony optimization in  Wireless Information            (Scopus)
           SDN                               Networks                        

  \[20\]   Dynamic placement of multiple     Knowledge-Based      IC1, IC2,  96%
           controllers based on SDN and      Systems              IC5        (Scopus)
           heuristic ACO                                                     

  \[21\]   SDN-controller placement for D2D  IEEE Access          IC2, IC5   90%
           communications                                                    (Scopus)

  \[22\]   Using metaheuristics (SA-MCSDN)   Future Internet      IC1, IC2   72%
           for multi-controller placement in (MDPI)                          (Scopus)
           SDN                                                               

  \[23\]   Multi-controller placement for    IEEE Access          IC2, IC3,  90%
           load balancing in SD-WAN                               IC5        (Scopus)

  \[24\]   Joint placement of controllers    IEEE J. on Selected  IC2, IC5   97%
           and gateways in SDN-enabled       Areas in Comm.                  (Scopus)
           5G-satellite network                                              

  \[25\]   The controller placement problem  Wireless Networks    IC2        83%
           for wireless SDN                                                  (Scopus)

  \[26\]   Simulated annealing-based optimal J. of King Saud      IC1, IC2,  89%
           controller placement in SDN with  University -- CIS    IC4        (Scopus)
           capacity constraint                                               

  \[27\]   Enhanced optimal placements of    J. of Ambient        IC1, IC2   77%
           multi-controllers in SDN          Intelligence and                (Scopus)
                                             Humanized Computing             

  \[28\]   Multi-controller placement        J. of Electronics    IC2, IC3   72%
           strategy based on latency and     and Information                 (Scopus)
           load in SDN                       Technology                      

  \[29\]   Dynamic SDN controller load       Future Internet      IC3, IC5   72%
           balancing                         (MDPI)                          (Scopus)

  \[30\]   EASM: Efficiency-aware switch     Peer-to-Peer         IC3, IC5   78%
           migration for balancing           Networking and                  (Scopus)
           controller loads in SDN           Applications                    

  \[31\]   Reliable controller placement in  Int. Journal of      IC2, IC4   75%
           SDN using reliability covering    Communication                   (Scopus)
           graph and cellular learning       Systems                         
           automata                                                          

  \[32\]   Multiple-level threshold load     Computer Networks    IC3        93%
           balancing in distributed SDN                                      (Scopus)
           controllers                                                       

  \[33\]   TSSM: Time-sharing switch         IEEE Trans. on       IC3, IC5   94%
           migration to balance the loads of Network and Service             (Scopus)
           distributed SDN controllers       Management                      

  \[34\]   Dynamic optimization for load     Computers and        IC1, IC3   88%
           balancing and energy efficiency   Electrical                      (Scopus)
           in SDN via krill herd             Engineering                     

  \[35\]   Performance computation and       The Journal of       IC4, IC5   85%
           implementation of distributed     Supercomputing                  (Scopus)
           controllers for reliable SDN                                      

  \[36\]   An intelligent way for optimal    Computers &          IC2, IC5   94%
           controller placements in SDN-IoT  Industrial                      (Scopus)
           networks for smart cities         Engineering                     

  \[37\]   Sequential game theory-based      Computer             IC6        91%
           multi-criterion network           Communications                  (Scopus)
           partitioning for CPP in SD-WAN                                    

  \[38\]   ESMLB: Efficient switch           IEEE Internet of     IC3, IC5   97%
           migration-based load balancing    Things Journal                  (Scopus)
           for multi-controller SDN in IoT                                   

  \[39\]   SQHCP: Secure-aware and           Computer Networks    IC2, IC4   93%
           QoS-guaranteed heterogeneous                                      (Scopus)
           controller placement for SDN                                      

  \[40\]   An adaptive load balancing scheme Computer Networks    IC3        93%
           for SDN controllers                                               (Scopus)

  \[41\]   Dynamic switch migration in       IEEE J. on Selected  IC3, IC5   97%
           distributed SDN to achieve        Areas in Comm.                  (Scopus)
           controller load balance                                           

  \[42\]   Application of an improved ant    The Journal of       IC1, IC3   85%
           colony algorithm in load          Supercomputing                  (Scopus)
           balancing of SDN                                                  

  \[43\]   Controller placement in SDN using The Journal of       IC1, IC6   85%
           game theory and a discrete hybrid Supercomputing                  (Scopus)
           metaheuristic algorithm                                           

  \[44\]   Controller placement in SDN using Cluster Computing    IC1, IC3   87%
           reinforcement learning and                                        (Scopus)
           metaheuristics                                                    

  \[45\]   PSO-HSL: Controller placement     Cluster Computing    IC1, IC3   87%
           using PSO with heterogeneous                                      (Scopus)
           switch load awareness in SD-IoT                                   

  \[46\]   Hybrid GA-PSO optimization for    Sensors (MDPI)       IC1, IC2,  86%
           controller placement in                                IC3        (Scopus)
           large-scale smart city IoT                                        
           networks                                                          

  \[47\]   Energy-efficient controller       Arabian Journal for  IC1, IC2   79%
           placement in SDN: a heuristic     Science and                     (Scopus)
           approach                          Engineering                     

  \[48\]   Neural network and                Telecommunication    IC1, IC4   82%
           metaheuristic-based backup        Systems                         (Scopus)
           controller assignment in                                          
           SDN-Smart Grid                                                    

  \[49\]   Energy-aware controller placement Int. Journal of      IC2, IC5   75%
           with delay guarantees for in-band Network Management              (Scopus)
           SDN                                                               

  \[50\]   Controller placement in SDN using The Journal of       IC1, IC2   85%
           the multi-objective antlion       Supercomputing                  (Scopus)
           algorithm                                                         

  \[51\]   A hybrid multi-objective          Journal of Network   IC1, IC2   83%
           algorithm for imbalanced          and Systems                     (Scopus)
           controller placement in SDN       Management                      

  \[52\]   A multi-controller placement      Symmetry (MDPI)      IC1, IC2   72%
           strategy for hierarchical                                         (Scopus)
           management of SDN                                                 

  \[53\]   A novel framework for capacitated Alexandria           IC1, IC2,  91%
           SDN controller placement:         Engineering Journal  IC4        (Scopus)
           balancing latency and reliability                                 
           with PSO                                                          

  \[54\]   Reliability-aware swarm-based     Digital              IC1, IC4   86%
           multi-objective optimization for  Communications and              (Scopus)
           controller placement in           Networks                        
           distributed SDN                                                   

  \[55\]   Metaheuristic algorithms for      Concurrency and      IC1, IC4   79%
           capacitated controller placement  Computation:                    (Scopus)
           in SDN with failure resilience    Practice &                      
                                             Experience                      

  \[56\]   Distributed controller placement  Journal of           IC5        72%
           in SDN with consistency and       Electrical and                  (Scopus)
           interoperability problems         Computer Engineering            

  \[57\]   Controller placement approach     Journal of High      IC2        68%
           with criteria balance in SDN      Speed Networks                  (Scopus)
           networks                                                          

  \[58\]   Load balancing strategy for SDN   The Journal of       IC3, IC5   85%
           multi-controller clusters based   Supercomputing                  (Scopus)
           on load prediction                                                

  \[59\]   Achieving balanced load           Electronics (MDPI)   IC3, IC5   82%
           distribution with RL-based switch                                 (Scopus)
           migration in distributed SDN                                      

  \[60\]   An improved switch migration      IEEE Open Journal of IC3, IC5   88%
           decision algorithm for SDN load   the Comm. Society               (Scopus)
           balancing                                                         

  \[61\]   A game model and fault recovery   Sensors (MDPI)       IC4, IC6   86%
           algorithm for SDN multi-domain                                    (Scopus)

  \[62\]   Effective controller placement in Computers, Materials IC1, IC2   76%
           SDN-IoT leveraging deep           & Continua                      (Scopus)
           Q-learning                                                        

  \[63\]   AP-DQN: Novel approach for CPP in Results in           IC1, IC2   80%
           SDN using deep reinforcement      Engineering                     (Scopus)
           learning                                                          

  \[64\]   MOOO-RDQN: Multi-objective        Journal of Network   IC1, IC2   93%
           optimization of CPP and traffic   and Computer                    (Scopus)
           monitoring in SDN                 Applications                    

  \[65\]   Distributed SDN model for         Computers &          IC2, IC5   88%
           scalability and quality of        Electrical                      (Scopus)
           service in flexible green energy  Engineering                     
           smart grid systems                                                
  -------------------------------------------------------------------------------------

4.  Data Extraction and Analysis

After selecting the 57 articles for the review, structured data
extraction was conducted to address the four predefined research
questions. For each study, the following information was recorded:

-   The type of metaheuristic algorithm, its variant, and whether the
    approach was single-method or hybrid;

-   The CPP objectives addressed, classified against the four
    performance dimensions of switch-to-controller latency, load
    balancing, deployment cost, and network resilience;

-   The network topology, scale, and the adopted experimental
    environment (simulation, emulation, or real testbed);

-   The reported performance metrics and their measured values, together
    with the baseline or comparator methods used;

-   The placement strategy type: static, dynamic, or distributed; and
    any SG-specific constraints or deployment context described;

-   The principal findings, along with any limitations or open problems
    identified by the authors.

The extracted information was organized and analyzed to identify
patterns, performance trends, and gaps in literature. The analysis began
descriptively, classifying studies by algorithm, theme, and performance
goal, then shifted to a thematic synthesis around research questions. No
statistical pooling was performed due to heterogeneity in topologies,
baselines, and metrics. All figures, comparisons, and analyses are based
on 57 primary studies. No secondary sources were used to support claims
about performance or CPP outcomes.

3.  Results

    1.  Comparative Methodological Analysis of Selected Articles

Analysis of 57 articles revealed key methodological patterns, with some
convergence and divergence in approaches to optimizing CPP in SDN. Each
study was examined based on four research questions, focusing on
algorithms, evaluation methods, and alignment between goals and
performance evidence. This highlights major trends, gaps in experimental
rigor, and areas for systematic research. Simulation was the primary
research approach, with most studies using custom simulators, MATLAB,
Python frameworks, or CPLEX to model SDN topologies and test controller
placement under controlled conditions. Many used Internet Topology Zoo
datasets for benchmarks, allowing some cross-study comparison of latency
and costs. Differences in network size, traffic, and failure scenarios
were noted. Some used small topologies with fewer than 50 nodes,
limiting applicability to real-world SDN deployments, especially in SG
environments with larger control planes.

A secondary cluster investigated reinforcement learning, including deep
reinforcement learning (e.g., DQN, Double DQN, and actor-critic), for
CPP as a sequential decision problem. These studies, related to RQ1 and
RQ3, showed better adaptation to dynamic scenarios but faced issues:
training was mostly simulated, testing on new topologies was rare, and
computational costs were seldom reported alongside placement metrics.
They primarily used average latency and the load-balance ratio to enable
qualitative comparison with metaheuristics, even in the absence of
quantitative data. A smaller group used game-theoretic models, such as
sequential game theory, Nash equilibrium, and cooperative frameworks, to
analyze multi-controller SDN architectures, providing insights into
controller interactions but seldom demonstrating real-world
applicability at SG scales. A key problem was the lack of unified
benchmarks, with different network partitions and payoff functions
hindering direct comparison. Emulation studies using platforms such as
Mininet and OpenFlow provided insights under realistic conditions but
were limited in scale, reporting, and reproducibility.

Simulation-based approaches dominated the responses to RQ1 and RQ2,
focusing on algorithm performance and metrics such as latency and
resilience. RQ3 studies mainly relied on RL and migration methods, with
less use of metaheuristics in real-time scenarios. RQ4 responses
identifying research gaps were often inferred from limitations rather
than from systematic analysis, highlighting a methodological gap. Many
studies also lacked methodological transparency, such as reporting
details or sensitivity analyses, affecting reproducibility, particularly
in hybrid metaheuristics where complex interactions lack ablation
studies.

Table 4 characterizes each study\'s evaluation approach, focus,
algorithm, RQ alignment, and limitations. Table 6 compares algorithmic
families, performance objectives, and placement quality against
baselines.

**Table 4.** Methodological characterisation of selected studies.

  ------------------------------------------------------------------------------------------------------
  Ref      Methodology        Architecture         Technique            RQ     Limitations
  -------- ------------------ -------------------- -------------------- ------ -------------------------
  \[4\]    Simulation         Multi-controller SDN GA + Pareto          RQ1,   Validated on limited
           (MATLAB)                                (multi-criteria      RQ2    standard topologies;
                                                   MCDM)                       external validity
                                                                               constrained

  \[5\]    Simulation         General SDN          PSO (heuristic       RQ1,   Single-objective
           (MATLAB)                                reliability model)   RQ2,   formulation limits
                                                                        RQ3    trade-off analysis;
                                                                               small-scale topology

  \[6\]    Simulation         Large-scale SDN      Modified NSGA-II     RQ1    Computational overhead
                                                                               not quantified at very
                                                                               large network scales

  \[12\]   Simulation +       Multi-hop wireless   GA-based             RQ1,   Wireless-specific
           Theoretical        SDN                  approximation        RQ4    evaluation; limited
                                                                               generalization to wired
                                                                               SDN topologies

  \[13\]   Simulation         Wireless SDN         GA (fault-tolerance  RQ1,   Wireless-specific;
                                                   scheme)              RQ2    limited failure scenario
                                                                               diversity evaluated

  \[14\]   Simulation         SD-WAN               NSGA-III with repair RQ1,   Repair operator overhead
                                                   operator             RQ2    not fully quantified in
                                                                               wide-area settings

  \[15\]   Simulation         General SDN          Heuristic (scalable  RQ1,   Simplified traffic model;
                                                   control plane)       RQ2    single-operator
                                                                               environment assumed

  \[16\]   Simulation         General SDN          QPSO                 RQ1    Discretization complexity
                                                   (quantum-enhanced           for combinatorial CPP not
                                                   PSO)                        addressed

  \[17\]   Simulation         General SDN          GA-PSO hybrid        RQ1,   Hyperparameter
                                                                        RQ2    sensitivity is not
                                                                               systematically evaluated
                                                                               across topologies

  \[18\]   Simulation         Multi-controller SDN HSA-PSO hybrid       RQ1,   Validated on specific
                                                                        RQ4    multi-controller
                                                                               topologies only; limited
                                                                               diversity

  \[19\]   Simulation         General SDN          ACO                  RQ1    Slow convergence in
                                                                               dynamic or large-scale
                                                                               topologies; no dynamic
                                                                               scenarios

  \[20\]   Simulation         Multi-controller SDN HACA (ACO +          RQ1,   Real-time adaptation
                                                   problem-specific     RQ4    overhead not quantified;
                                                   heuristics)                 synthetic traffic model

  \[21\]   Simulation         SDN for D2D          Heuristic placement  RQ2,   D2D-specific; limited
                              communication                             RQ4    cross-architecture
                                                                               generalization to other
                                                                               SDN types

  \[22\]   Simulation         Multi-controller SDN SA + metaheuristic   RQ1,   Temperature schedule
                                                   hybrid               RQ4    sensitive to problem
                                                                               instance; tuning overhead
                                                                               is high

  \[23\]   Simulation         SD-WAN               Multi-controller +   RQ2,   Wide area specific;
                                                   load balancing       RQ3,   simulated rather than
                                                   heuristic            RQ4    real-world traffic
                                                                               conditions

  \[24\]   Mathematical       SDN + 5G + Satellite Joint                RQ2,   Satellite integration
           optimization                            controller/gateway   RQ4    assumptions simplified;
                                                   optimization                no empirical validation
                                                                               conducted

  \[25\]   Theoretical        Wireless SDN         Mathematical         RQ1,   Analytical only; no
                                                   placement model      RQ2    simulation or empirical
                                                                               validation conducted

  \[26\]   Simulation         General SDN          Simulated Annealing  RQ1,   Capacity constraint
                                                   (SA)                 RQ2,   formulation may
                                                                        RQ3    underestimate real-world
                                                                               failure complexity

  \[27\]   Simulation         Multi-controller SDN Enhanced heuristic   RQ1,   Limited workload variety;
                                                   placement            RQ4    single network
                                                                               configuration evaluated

  \[28\]   Simulation         Multi-controller SDN GA-based latency and RQ1,   Reproducibility limited;
                                                   load model           RQ3    specialized-language
                                                                               publication

  \[29\]   Simulation         Multi-controller SDN Two-tier clustering  RQ3,   Inter-tier coordination
                                                   (dynamic)            RQ4    overhead not quantified;
                                                                               fixed topology

  \[30\]   Simulation         Multi-controller SDN EASM (switch         RQ3,   Efficiency metrics
                                                   migration            RQ4    complex to configure
                                                   efficiency)                 across heterogeneous
                                                                               topologies

  \[31\]   Simulation         General SDN          Reliability covering RQ1,   The scalability of the
                                                   graph + CLA          RQ2    complex reliability model
                                                                               has not been evaluated at
                                                                               a large scale

  \[32\]   Simulation         Distributed SDN      MTLB (multi-level    RQ3    Threshold boundaries
                                                   threshold)                  sensitive to traffic
                                                                               distribution patterns

  \[33\]   Simulation         Distributed SDN      TSSM (time-sharing   RQ3,   Scheduled migrations may
                                                   switch migration)    RQ4    lag rapid, unpredictable
                                                                               load shifts

  \[34\]   Simulation         Multi-controller SDN Krill Herd           RQ1,   Energy efficiency model
                                                   Metaheuristic        RQ3    simplified; evaluated
                                                                               under single-operator
                                                                               settings

  \[35\]   Simulation +       Distributed SDN      Reliability-based    RQ2,   Limited experimental
           Empirical                               heuristic            RQ4    scale; reproducibility
                                                                               constrained by specific
                                                                               setup

  \[36\]   Simulation         SDN-IoT (smart city) Clustering +         RQ2,   Smart city-specific
                                                   heuristic placement  RQ4    evaluation; limited
                                                                               cross-domain
                                                                               generalization

  \[37\]   Game-theoretic     SD-WAN               Sequential game      RQ1,   Nash equilibrium
                                                   theory               RQ4    convergence not
                                                                               guaranteed in all network
                                                                               topologies

  \[38\]   Simulation         SDN-IoT              ESMLB (switch        RQ3,   IoT-specific formulation;
                              (multi-controller)   migration)           RQ4    limited generalization to
                                                                               other SDN deployment
                                                                               types

  \[39\]   Simulation         Heterogeneous SDN    GA + security and    RQ1,   Security threat models
                                                   QoS constraints      RQ2    may not reflect realistic
                                                                               attack surfaces

  \[40\]   Simulation         Multi-controller SDN Adaptive MTLB        RQ3    Threshold tuning remains
                                                   (adjustable                 sensitive to traffic
                                                   thresholds)                 profile; no dynamic
                                                                               adaptation

  \[41\]   Simulation         Distributed SDN      BalCon / BalConPlus  RQ3,   May sacrifice placement
                                                   (switch migration)   RQ4    optimality for
                                                                               computational simplicity
                                                                               at scale

  \[42\]   Simulation         Multi-controller SDN Improved ACO         RQ1,   Convergence slow in
                                                                        RQ3    large-scale or highly
                                                                               dynamic network scenarios

  \[43\]   Game-theoretic +   Multi-controller SDN Game theory +        RQ1,   Equilibrium convergence
           Simulation                              discrete hybrid      RQ4    not guaranteed in all
                                                   metaheuristic               multi-controller
                                                                               topologies

  \[44\]   Simulation         Multi-controller SDN Bedbug-GLA (RL +     RQ1,   Training complexity high;
           (RL-based)                              metaheuristic        RQ3,   cross-topology
                                                   hybrid)              RQ4    generalization limited

  \[45\]   Simulation         SD-IoT               PSO-HSL              RQ1,   Tailored to SD-IoT
                                                   (heterogeneous       RQ3    context; generalization
                                                   switch load)                to wired SDN requires
                                                                               validation

  \[46\]   Simulation         SDN-IoT (NB-IoT /    Hybrid GA-PSO        RQ1,   Single NB-IoT topology
                              smart city)                               RQ3    evaluated; applicability
                                                                               to wired SDN unvalidated

  \[47\]   Simulation         General SDN          GA, GWO, HSA         RQ1,   Energy model simplified;
                                                   comparison           RQ2    algorithms assessed
                                                                               independently rather than
                                                                               jointly

  \[48\]   Simulation         SDN-Smart Grid       Neural network +     RQ1,   SG topology simplified;
                                                   metaheuristic        RQ2    real-grid empirical
                                                                               validation absent

  \[49\]   Mathematical +     In-band SDN (WAN)    Energy-aware         RQ2    The load-dependent power
           Simulation                              optimization model          model generalization is
                                                                               not fully characterized

  \[50\]   Simulation         Multi-controller SDN Antlion Optimization RQ1,   Fewer benchmark
                                                   (ALO)                RQ2    comparisons than GA/PSO
                                                                               equivalent baselines

  \[51\]   Simulation         Multi-controller SDN MOMPA (Marine        RQ1,   Pareto front quality
                                                   Predator +           RQ2    limited; real-world
                                                   multi-objective)            deployment validation
                                                                               absent

  \[52\]   Simulation         Hierarchical SDN     Improved HHO (Harris RQ1,   Chaotic initialization
                                                   Hawks Optimization)  RQ4    sensitivity to parameter
                                                                               configuration

  \[53\]   Simulation         General SDN          PSO (capacitated     RQ1,   n-1 failure assumption
                                                   failure model)       RQ2    may underestimate
                                                                               cascading controller
                                                                               failures

  \[54\]   Simulation         Distributed SDN      RDMCP-PSO (hybrid    RQ1,   Evaluated on standard
                                                   heuristic-swarm)     RQ2    topologies only; no
                                                                               dynamic placement
                                                                               scenarios

  \[55\]   Simulation         General SDN          EGA, PSO, MFO, GWO   RQ1,   Does not address
                                                   comparison           RQ2    real-time adaptability or
                                                                               dynamic CPP requirements

  \[56\]   Simulation +       Distributed SDN      Consistency and      RQ2,   Desynchronization
           Theoretical                             interoperability     RQ4    scenario coverage limited
                                                   model                       to specific topology
                                                                               configurations

  \[57\]   Simulation         General SDN          Multi-criteria       RQ1,   Inter-controller latency
                                                   placement model      RQ2    model simplified;
                                                                               single-path routing
                                                                               assumed

  \[58\]   Simulation         Multi-controller SDN Deep learning load   RQ3,   Requires historical
           (ML-based)                              prediction           RQ4    traffic data; cold-start
                                                                               problem not addressed

  \[59\]   Simulation         Distributed SDN      RL-based switch      RQ3,   Fixed topology training;
           (RL-based)                              migration            RQ4    cross-topology
                                                                               generalization limited

  \[60\]   Simulation         Distributed SDN      ISMDA (improved      RQ3,   Migration overhead
                                                   switch migration)    RQ4    optimization adds
                                                                               algorithmic complexity

  \[61\]   Game-theoretic +   Multi-domain SDN     Game-enhanced        RQ2,   Multi-domain coordination
           Simulation                              autonomous fault     RQ4    overhead increases
                                                   recovery                    significantly with
                                                                               network scale

  \[62\]   Simulation (DRL)   SDN-IoT              Deep Q-Learning (DQL RQ1,   Fixed topology training;
                                                   / MDP)               RQ4    convergence cost not
                                                                               quantified

  \[63\]   Simulation (DRL)   General SDN          AP-DQN (adaptive     RQ1,   Sensitive to operator
                                                   DQN + clustering)    RQ4    preference weighting;
                                                                               policy tuning overhead

  \[64\]   Simulation (DRL)   General SDN          MOOO-RDQN (dueling   RQ1,   Cross-topology
                                                   DQN + multi-step RL) RQ4    generalization remains an
                                                                               open and unresolved
                                                                               challenge

  \[65\]   Simulation         SDN-Smart Grid       Distributed SDN +    RQ2,   Scalability evaluated at
                                                   Elephant-Mice flow   RQ4,   a limited node count vs.
                                                   classification              real SG deployment scale
  ------------------------------------------------------------------------------------------------------

Table 4 summarizes the characteristics of 57 studies, including
evaluation methods, focus, techniques, research questions, and
limitations. Most studies rely on simulation using MATLAB, Python, or
custom simulators, with a few using emulation like Mininet or real
testbeds. This highlights a focus on algorithm development and
benchmarking rather than on operational validation, a common limitation.

Table 5 summarizes 57 studies on CPP strategies, including algorithms,
objectives, network details, baselines, and performance. Separating
methodology (Table 4) from outcomes improves clarity but reveals a gap:
inconsistent reporting of results across varied metrics, baselines, and
scales hampers cross-study comparisons. Together, these tables highlight
future research opportunities, such as hybrid metaheuristics with
large-scale validation and benchmarking standards for systematic
comparisons.

**Table 5**. CPP-related strategies and quantitative results reported by
primary studies.

  -----------------------------------------------------------------------------------------------------------
  Ref      Technique            Objectives    Topology           Baseline            Reported Results
  -------- -------------------- ------------- ------------------ ------------------- ------------------------
  \[4\]    GA + Pareto (MCDM)   Latency,      Standard SDN       ILP, greedy         Pareto-optimal placement
                                resilience,   topologies (ITZ)   placement           across multiple CPP
                                cost                                                 objectives

  \[5\]    PSO (heuristic       Latency,      Small-scale SDN    Random placement,   Reported enhancement of
           reliability model)   resilience    topologies         k-median            network resilience and
                                                                                     communication efficiency

  \[6\]    Modified NSGA-II     Latency,      Large-scale SDN    Standard NSGA-II,   Placement quality
                                scalability   (ITZ)              ILP                 improves over standard
                                                                                     NSGA-II at large scales.

  \[12\]   GA-based             Latency, cost Multi-hop wireless Optimal ILP, greedy Near-optimal solutions
           approximation                      SDN topologies                         achieved at larger
                                                                                     topologies within
                                                                                     feasible computation.

  \[13\]   GA (fault-tolerance  Resilience,   Wireless SDN       Random, heuristic   Network stability
           scheme)              latency       topologies         baseline            maintained despite
                                                                                     controller failure
                                                                                     reports

  \[14\]   NSGA-III with repair Latency,      SD-WAN topologies  Standard NSGA-III,  Reported constraint
           operator             cost,         (ITZ)              NSGA-II             violation reduction in
                                resilience                                           wide-area SD-WAN
                                                                                     deployments

  \[15\]   Heuristic (scalable  Latency, load General SDN        Traditional         High controller
           control plane)       balancing     (simulated         distributed control utilization and low
                                              topologies)                            latency achieved
                                                                                     simultaneously.

  \[16\]   QPSO                 Latency       General SDN        Standard PSO, GA    Faster convergence and
           (quantum-enhanced                  topologies                             more diverse populations
           PSO)                                                                      than standard PSO.

  \[17\]   GA-PSO hybrid        Latency, load General SDN (ITZ)  Standalone GA,      Outperforms separate GA
                                balancing                        standalone PSO      and PSO on combined CPP
                                                                                     goals.

  \[18\]   HSA-PSO hybrid       Latency,      Multi-controller   PSO, HSA standalone Improved
                                resilience    SDN topologies                         multi-controller
                                                                                     placement robustness
                                                                                     over individual
                                                                                     algorithm baselines.

  \[19\]   ACO                  Latency, load General SDN        GA, random          Acceptable placement
                                balancing     topologies         placement           quality in stable
                                                                                     topologies; slow
                                                                                     convergence at large
                                                                                     scale.

  \[20\]   HACA (ACO +          Latency, load Multi-controller   Standard ACO, GA    Real-time controller
           heuristics)          balancing     SDN (simulated)                        reassignment achieved at
                                                                                     viable SDN rates.

  \[21\]   Heuristic placement  Latency, cost SDN for D2D        Random, ILP         D2D placement quality
                                              communication                          improvement over
                                                                                     baseline methods.

  \[22\]   SA + metaheuristic   Latency,      Multi-controller   Standalone SA, PSO  Avoidance of local
           hybrid               resilience    SDN topologies                         minima in
                                                                                     multi-controller
                                                                                     placement is
                                                                                     demonstrated.

  \[23\]   Multi-controller +   Load          SD-WAN (simulated) Static placement,   Steady performance
           load balancing       balancing,                       greedy              despite high SD-WAN
           heuristic            latency                                              traffic variability.

  \[24\]   Joint                Latency, cost SDN + 5G +         ILP, random         Low-latency
           controller/gateway                 Satellite network  placement           communication for SG
           optimization                                                              applications in complex
                                                                                     geographies.

  \[25\]   Mathematical         Latency,      Wireless SDN       Exact solver,       Reported theoretical CPP
           placement model      resilience    (analytical)       heuristic           placement bounds.

  \[26\]   Simulated Annealing  Latency,      General SDN (ITZ)  ILP, GA, random     High communication
           (SA)                 resilience,                                          reliability maintained
                                cost                                                 despite failure and
                                                                                     generation volatility.

  \[27\]   Enhanced heuristic   Latency, load Multi-controller   Standard heuristic, Placement performance
           placement            balancing     SDN (simulated)    random              improves over baseline.

  \[28\]   GA-based latency and Latency, load Multi-controller   Random placement,   Latency reduction in
           load model           balancing     SDN (simulated)    k-means             multi-controller setups

  \[29\]   Two-tier clustering  Load          Multi-controller   Static threshold,   Near-optimal switch
           (dynamic)            balancing     SDN (simulated)    greedy              assignment without full
                                                                                     global re-optimisation
                                                                                     cost.

  \[30\]   EASM (switch         Load          Multi-controller   Standard migration, Controller turnaround
           migration            balancing,    SDN (simulated)    TSSM                time minimized while
           efficiency)          latency                                              maintaining load balance
                                                                                     ratios.

  \[31\]   Reliability covering Resilience,   General SDN        Random placement,   Guarantees single-point
           graph + CLA          latency       topologies         ILP                 controller failure
                                                                                     coverage; reports energy
                                                                                     consumption
                                                                                     co-optimized.

  \[32\]   MTLB (multi-level    Load          Distributed SDN    Single-threshold,   Faster response time and
           threshold)           balancing     (simulated)        static              throughput than fixed
                                                                                     thresholds.

  \[33\]   TSSM (time-sharing   Load          Distributed SDN    Static migration,   Low migration cost
           switch migration)    balancing,    (simulated)        random              achieved; controller
                                latency                                              congestion spikes
                                                                                     reduced.

  \[34\]   Krill Herd           Latency, load Multi-controller   PSO, GA, ACO        Dynamic load
           Metaheuristic        balancing     SDN (simulated)                        optimization with energy
                                                                                     efficiency gains.

  \[35\]   Reliability-based    Resilience,   Distributed SDN    Random placement,   Distributed control is
           heuristic            latency       (simulation +      ILP                 maintained during
                                              empirical)                             controller failure.

  \[36\]   Clustering +         Latency, load SDN-IoT smart city Standard heuristic, Optimal IoT controller
           heuristic placement  balancing     topologies         k-means             placement for smart city
                                                                                     SG scenarios.

  \[37\]   Sequential game      Latency, cost SD-WAN (ITZ)       Non-cooperative     Near-optimal domain
           theory                                                placement, ILP      division at a fraction
                                                                                     of the cost of
                                                                                     exhaustive search.

  \[38\]   ESMLB (switch        Load          SDN-IoT            Standard migration, Efficient IoT switch
           migration)           balancing,    multi-controller   random              migration for
                                latency       (simulated)                            multi-controller SDN
                                                                                     demonstrated

  \[39\]   GA + security and    Latency,      Heterogeneous SDN  Standard GA, random Achieved QoS guaranteed,
           QoS constraints      resilience    (simulated)                            security-constrained
                                                                                     placement.

  \[40\]   Adaptive MTLB        Load          Multi-controller   Fixed-threshold,    Outperforms
           (adjustable          balancing     SDN (simulated)    MTLB                fixed-threshold load
           thresholds)                                                               balancing in all
                                                                                     scenarios.

  \[41\]   BalCon / BalConPlus  Load          Distributed SDN    Standard migration, Low overhead load
           (switch migration)   balancing,    (simulated)        random              balancing in distributed
                                cost                                                 SDN.

  \[42\]   Improved ACO         Latency, load Multi-controller   Standard ACO, PSO,  Competitive load
                                balancing     SDN (ITZ)          GA                  balancing versus
                                                                                     baseline ACO and
                                                                                     heuristic methods.

  \[43\]   Game theory +        Latency,      Multi-controller   Non-cooperative     Reduced propagation
           discrete hybrid      resilience,   SDN (simulated)    game, PSO           latency and deployment
           metaheuristic        cost                                                 cost compared to
                                                                                     standalone methods.

  \[44\]   Bedbug-GLA (RL +     Load          Multi-controller   State-of-the-art    18% improvement in
           metaheuristic        balancing,    SDN (simulated)    metaheuristic       maximum controller load;
           hybrid)              cost                             baselines           69% reduction in
                                                                                     congested controller
                                                                                     overload compared with
                                                                                     state-of-the-art
                                                                                     baselines.

  \[45\]   PSO-HSL              Load          SD-IoT (simulated) Standard PSO,       Reported improvements in
           (heterogeneous       balancing,                       random placement    controller load balance
           switch load)         latency                                              and switch-to-controller
                                                                                     latency.

  \[46\]   Hybrid GA-PSO        Latency, load SDN-IoT NB-IoT     Standalone GA,      Outperforms standalone
                                balancing     smart city (2000   standalone PSO      GA and PSO in load
                                              nodes)                                 balance, packet loss,
                                                                                     and energy efficiency.

  \[47\]   GA, GWO, HSA         Latency,      General SDN        ILP, random         Energy savings over 45%
           comparison           deployment    (simulated)        placement           in real-world networks;
                                cost                                                 latency constraints met.

  \[48\]   Neural network +     Resilience,   SDN-Smart Grid     Reactive placement, Reduced packet loss and
           metaheuristic        latency, load (simulated)        random              backup controller
                                balancing                                            selection overhead in SG
                                                                                     scenarios.

  \[49\]   Energy-aware         Latency, cost In-band SDN WAN    Standard ILP,       Energy-aware,
           optimization model                 (simulated)        heuristic           delay-guaranteed
                                                                                     placement with selective
                                                                                     relay-switch
                                                                                     deactivation.

  \[50\]   Antlion Optimization Latency, cost Multi-controller   GA, PSO, ACO        Competitive placement
           (ALO)                              SDN (ITZ)                              quality versus GA and
                                                                                     PSO baselines on real
                                                                                     network topologies.

  \[51\]   MOMPA (Marine        Latency, load Multi-controller   NSGA-II, MOPSO      Superior Pareto-front
           Predator +           balancing,    SDN (ITZ)                              quality versus NSGA-II
           multi-objective)     cost                                                 on ITZ datasets.

  \[52\]   Improved HHO (Harris Latency,      Hierarchical SDN   Standard HHO, PSO,  Reported improvements in
           Hawks Optimization)  resilience    (simulated)        GA                  joint latency,
                                                                                     reliability, link
                                                                                     failure, and cost
                                                                                     optimization.

  \[53\]   PSO (capacitated     Latency,      General SDN (ITZ)  ILP, random,        Average propagation
           failure model)       resilience                       k-median            latency is minimized
                                                                                     while operating under up
                                                                                     to n-1 controller
                                                                                     failures.

  \[54\]   RDMCP-PSO (hybrid    Resilience,   Distributed SDN    Standalone PSO,     Outperforms baseline CPP
           heuristic-swarm)     load          (ITZ)              heuristic baselines algorithms in load
                                balancing                                            balance and fault
                                                                                     tolerance.

  \[55\]   EGA, PSO, MFO, GWO   Latency,      General SDN (ITZ)  ILP, random         GWO balances solution
           comparison           cost,                            placement           quality and convergence
                                resilience                                           speed.

  \[56\]   Consistency and      Latency,      Distributed SDN    Standard            Demonstrated forwarding
           interoperability     resilience    (simulated)        distributed         loop and black hole
           model                                                 placement           prevention under
                                                                                     desynchronization.

  \[57\]   Multi-criteria       Latency, cost General SDN        Random, greedy      Balanced placement
           placement model                    (simulated)        placement           improvement vs.
                                                                                     single-criterion
                                                                                     approaches

  \[58\]   Deep learning load   Load          Multi-controller   TSSM, static        16% and 8% reduction in
           prediction           balancing     SDN (simulated)    threshold           migration costs compared
                                                                                     to time-sharing and
                                                                                     other reactive
                                                                                     baselines.

  \[59\]   RL-based switch      Load          Distributed SDN    Reactive migration, Up to 34% better
           migration            balancing     (simulated)        static assignment   normalized load
                                                                                     balancing vs. existing
                                                                                     schemes

  \[60\]   ISMDA (improved      Load          Distributed SDN    Standard migration  Achieved optimized
           switch migration)    balancing,    (simulated)        decision algorithms migration costs and
                                cost                                                 load-balancing variation
                                                                                     simultaneously.

  \[61\]   Game-enhanced        Resilience,   Multi-domain SDN   Standard fault      Fast fault recovery with
           autonomous fault     latency       (simulated)        recovery, random    minimal migration cost
           recovery                                                                  in multi-domain SDN.

  \[62\]   Deep Q-Learning (DQL Latency,      SDN-IoT            Standard DQN,       Cumulative delay
           / MDP)               resilience    (simulated)        heuristic baselines reduction via learned
                                                                                     placement and migration
                                                                                     policy.

  \[63\]   AP-DQN (adaptive     Latency, load General SDN        Standard DQN, PSO   Joint optimization of
           DQN + clustering)    balancing,    (simulated)                            latency, traffic load,
                                resilience                                           and security.

  \[64\]   MOOO-RDQN (dueling   Latency, load General SDN        Standard DQN,       Improved training
           DQN + multi-step RL) balancing     (simulated)        Double DQN          stability and solution
                                                                                     quality versus the
                                                                                     standard DQN baseline.

  \[65\]   Distributed SDN +    Latency, load SDN-SG (simulated) Standard            Controller workload and
           Elephant-Mice flow   balancing                        distributed         response time decrease
           classification                                        placement           as DER network size
                                                                                     grows.
  -----------------------------------------------------------------------------------------------------------

The quantitative values in Table 5 are drawn exclusively from
performance results explicitly reported by the respective primary
studies under their specific experimental configurations. Reported
figures and comparative outcomes reflect evaluations against the
baseline methods defined within each original study and should not be
interpreted as directly comparable across heterogeneous experimental
setups, given the substantial variation in network topology, scale,
traffic model, and baseline definition across the 57 included articles.

Across the analyzed works, common CPP optimization strategies include:
(i) hybrid metaheuristics combining exploration with local search or
swarm intelligence, like GA-PSO, HSA-PSO, and ACO-heuristics; (ii)
reinforcement learning frameworks framing CPP as a Markov Decision
Process for real-time placement; (iii) switch migration mechanisms,
including time-sharing, efficiency-aware, and threshold-based
strategies, for load rebalancing across distributed controllers; (iv)
multi-objective approaches balancing latency, load, cost, and
resilience; and (v) game-theoretic models capturing strategic
interdependencies in multi-controller placement within SDN domains.
Where explicitly quantified in the primary studies, the three confirmed
numerical results span load-balancing improvements of 18% to 69%
**\[**44**\]**, migration cost reductions of 8% to 16% **\[**58**\]**,
and load-balancing gains of up to 34% **\[**59**\]**. The remaining
studies report performance improvements relative to their respective
baselines without providing normalized figures, reflecting the absence
of a unified benchmarking standard in CPP literature and constituting
one of the principal methodological gaps this review identifies.
Establishing shared evaluation benchmarks: common topologies, failure
models, and reporting conventions. would be a concrete and tractable
direction for future work, substantially improving the reproducibility
and cross-study comparability of CPP research.

2.  Metaheuristic Optimisation Techniques

The 57 studies show that metaheuristic optimization has become the
primary method for solving CPP in SDN, replacing exact methods such as
ILP for large networks. As network size and objectives grow, exact
solvers become infeasible, while metaheuristics offer a practical
balance between solution quality and runtime that scales well. The
literature mainly focuses on three algorithm families: GA, PSO, and ACO,
along with hybrid and reinforcement learning approaches that combine
multiple methods to overcome limitations.

1.  GA

GA is the most widely represented algorithm family across the corpus,
appearing in single-objective, multi-objective, and hybrid formulations
across a broad range of SDN deployment contexts. Its prevalence reflects
two structural advantages for CPP: the population-based representation
naturally accommodates the discrete, combinatorial nature of controller
placement decisions, and the crossover and mutation operators provide
principled mechanisms for exploring the irregular, multimodal fitness
landscapes that characterize multi-objective CPP. Jalili et al.
**\[**4**\]** apply a GA-based multi-criteria decision-making model to
derive Pareto-optimal controller placements simultaneously minimizing
latency, deployment cost, and resilience trade-offs across ITZ
benchmarks. Jalili et al. \[6\] demonstrate that a modified NSGA-II can
sustain placement quality at large network scales where standard
multi-objective solvers incur prohibitive computational overhead.
Adekoya and Aneiba \[14\] extend this to SD-WAN environments,
introducing a repair-based operator to NSGA-III that resolves constraint
violations arising in wide-area deployments without sacrificing
Pareto-front diversity. Liao et al. \[17\] propose a GA variant that
incorporates PSO-based mutation, demonstrating that cross-pollination
between algorithm families at the operator level can improve convergence
behavior without the full complexity of a hybrid framework. Across GA
contributions, a consistent limitation is hyperparameter sensitivity:
population size, crossover rate, and mutation probability interact in
ways that are rarely subjected to systematic ablation analysis, and the
optimal configuration frequently varies across topologies, limiting the
transferability of reported results.

2.  PSO

PSO is the second most prevalent algorithm family, valued primarily for
its computational efficiency and its capacity to converge rapidly on
near-optimal solutions in continuous and hybrid search spaces. Zhang et
al. \[16\] propose a quantum-enhanced PSO variant that introduces
superposition-based position updates to increase population diversity
and avoid the premature convergence that standard PSO exhibits on large
CPP instances. Radam et al. \[18\] combine PSO with the Harmony Search
Algorithm in a hybrid HSA-PSO framework, demonstrating improved
robustness in multi-controller placement across topologies where
standalone PSO stagnates. Singh et al. \[53\] apply PSO to a capacitated
controller placement model that simultaneously minimizes average
propagation latency and guarantees network operation under up to n-1
simultaneous controller failures, producing a practically important
result for fault-sensitive deployments. Ibrahim et al. \[54\] propose
RDMCP-PSO, a hybrid heuristic-swarm approach for distributed SDN that
optimizes switch assignments under control plane failures, consistently
outperforming standalone CPP baselines in both load balance and fault
tolerance dimensions. The principal limitation of PSO across the
reviewed contributions is its sensitivity to the discretization of the
placement search space: continuous-space PSO update rules require
adaptation for combinatorial CPP instances, and the quality of this
adaptation varies considerably across studies, with few papers providing
a systematic justification for the discretization strategy adopted.

3.  ACO

ACO is less widely used than GA or PSO but offers a structural affinity
with CPP that several authors explicitly exploit: the pheromone-based
construction of placement solutions maps naturally onto the iterative
switch-to-controller assignment process, and the evaporation mechanism
provides an implicit memory of historically strong assignments. Frdiesa
\[19\] applies a standard ACO formulation to CPP and demonstrates
acceptable placement quality in stable topologies, while acknowledging
that convergence slows substantially in dynamic or large-scale
scenarios. Li et al. \[20\] extend this with a heuristic ACO variant
(HACA), that integrates problem-specific desirability functions into the
ant construction process, achieving real-time controller reassignment at
operationally viable rates. Zheng et al. \[42\] apply an improved ACO to
the combined latency and load balancing objective, demonstrating
competitive performance against PSO and GA baselines on ITZ datasets.
The recurring limitation of ACO in the CPP context is the computational
overhead of pheromone update at scale: as network size grows, the number
of switch-controller pairs that require pheromone maintenance increases
quadratically, and few studies address this scalability directly.

4.  Hybrid and Emerging Approaches

The most recent contributions in the corpus reflect a clear
methodological trajectory away from single-algorithm applications toward
hybrid frameworks that combine the complementary strengths of multiple
methods. Sirjani et al. **\[**44**\]** combine reinforcement learning
with a novel metaheuristic in the Bedbug-GLA framework, achieving an 18%
improvement in maximum controller load and a 69% reduction in congested
controller overload relative to state-of-the-art baselines, the largest
quantified improvement reported across the corpus. Memon et al. \[46\]
demonstrate that a hybrid GA-PSO framework outperforms both standalone
methods across latency, load balancing, packet loss, and energy
efficiency objectives on a 2000-node NB-IoT smart city topology,
representing one of the largest scale evaluations in the corpus.
Kazemian and Mirabi \[50\] introduce the multi-objective Antlion
optimization algorithm to CPP, and Firouz et al. \[51\] propose MOMPA, a
Marine Predator Algorithm variant, demonstrating superior Pareto-front
quality over NSGA-II on ITZ datasets. Deep reinforcement learning
approaches, including Deep Q-Networks \[62\], AP-DQN \[63\], and
MOOO-RDQN \[64\], formulate CPP as a Markov Decision Process and learn
placement policies through iterative interaction with the environment,
demonstrating competitive solution quality but leaving cross-topology
generalization and training cost unresolved open problems.

The metaheuristic review covers RQ1 broadly in algorithms but lacks
experimental consistency. ITZ benchmarks allow some cross-study
comparison, but the absence of shared failure models and traffic
profiles means that claims of algorithmic superiority are mostly
topology and baseline-specific. Creating a standard CPP benchmark, like
ImageNet for computer vision, is a key open challenge.

3.  SDN Performance Objectives in CPP

Addressing RQ2, this subsection examines how the 57 included studies
address the four principal performance dimensions established in the
search protocol: switch-to-controller latency, load balancing,
deployment cost, and network resilience, analyzing which objectives are
most frequently targeted, which are treated in isolation, which are
co-optimized within a single placement framework, and where explicit
characterization of trade-offs between competing objectives is present
or absent.

1.  Switch-to-Controller Latency

Latency is the most consistently addressed performance objective across
the corpus, appearing in most included studies either as a primary
optimisation target or as a secondary constraint. This prevalence
reflects the fundamental role that propagation delay plays in SDN
operation: every control decision, flow rule installation, topology
update, and failure response requires a round trip between a switch and
its assigned controller, and the cumulative effect of suboptimal
controller positioning on end-to-end network responsiveness is both
immediate and measurable. Studies addressing latency as a primary
objective span all three metaheuristic families. Jalili et al.
**\[**4**\]** incorporate latency as one of three Pareto objectives in a
multi-criteria decision-making model, demonstrating that placement
solutions which minimise average switch-to-controller delay need not
sacrifice resilience or cost, provided the optimisation framework is
sufficiently expressive. Shi et al. \[30\] propose a multi-controller
placement strategy in which a GA first determines controller locations
to minimise propagation delay, followed by a secondary optimisation
stage that addresses load balancing, thereby establishing a sequenced
rather than simultaneous treatment of the two objectives. Singh et al.
\[53\] impose a capacitated latency constraint within a PSO framework,
demonstrating that average propagation delay can be minimised while
simultaneously guaranteeing operation under up to n-1 controller
failures, a practically important result for fault-sensitive SDN
deployments. A recurring limitation across latency-focused studies is
the use of propagation delay as a proxy for the full control-plane
round-trip time: processing delay at the controller and queuing delay at
the switch are rarely modelled, which means reported latency figures
likely underestimate the true switch-to-controller communication cost in
loaded operational networks.

2.  Load Balancing

Load balancing is the second most frequently addressed objective,
appearing across many studies. The problem is structurally distinct from
latency minimization: while latency is determined primarily by the
geographic positioning of controllers relative to switches, load balance
depends on the dynamic distribution of control traffic across the
control plane, which changes continuously as network conditions evolve.
This distinction motivates two broad categories of contribution in the
reviewed literature. The first category comprises static placement
approaches that incorporate load as a placement objective alongside
latency, producing initial controller configurations that distribute
switch assignments equitably across the control plane. Huang et al.
\[15\] demonstrate that a scalable heuristic can simultaneously achieve
high controller utilization and low latency in general SDN topologies,
while Liao et al. \[17\] show that a GA-PSO hybrid outperforms
standalone methods on combined latency and load-balance objectives
across ITZ benchmarks. The second, larger category addresses load
balancing as a dynamic problem that requires runtime redistribution of
switch-to-controller assignments via migration. Mokhtar et al. \[32\]
introduce multi-level threshold load balancing, demonstrating better
response time and throughput than fixed-threshold schemes by
partitioning controller load into graduated levels and dynamically
adjusting migration thresholds. Lai et al. \[33\] propose time-sharing
switch migration, scheduling migrations across time slots to
redistribute load at a lower migration cost than reactive approaches.
Xiao et al. **\[**58**\]** advance this further with a deep learning
load prediction model that reduces migration cost by 16% and 8% over
time-sharing and reactive threshold baselines, respectively, by
anticipating load imbalances before they materialize. Yeo et al.
**\[**59**\]** demonstrate that a reinforcement learning-based migration
policy achieves up to 34% improvement in normalized load balancing over
existing schemes by learning the correlation structure between
controller resource types rather than assuming a linear load model.
Across both categories, a consistent limitation is the treatment of load
balancing and latency as separable objectives: studies that optimize
placement for latency first and address load in a subsequent migration
stage rarely characterize the latency penalty incurred by migration
events, leaving the trade-off between placement stability and load
balance poorly quantified.

3.  Deployment Cost

Deployment cost is addressed less frequently than latency or load
balancing and is more often treated as a constraint than as a primary
optimization objective. This reflects a structural feature of the CPP
literature: deployment cost is difficult to model generically because it
depends on infrastructure assumptions, whether controllers are physical
or virtual, whether dedicated hardware is required, whether existing
network nodes can host controller software, which vary substantially
across deployment contexts and are rarely specified in detail in
simulation-based studies. Where cost is addressed, it typically appears
as a component of multi-objective formulation. Adekoya and Aneiba \[14\]
incorporate installation cost as one of three objectives in an NSGA-III
framework for SD-WAN CPP, demonstrating that the repair-based operator
reduces constraint violations without degrading cost-efficiency on the
Pareto front. Killi et al. \[37\] treat deployment cost implicitly
through a game-theoretic network partitioning framework, where the cost
of controller placement is reflected in the payoff structure of the
sequential game and near-optimal domain division is achieved at a
fraction of exhaustive search cost. Firouz et al. \[51\] address cost
explicitly within MOMPA, demonstrating superior Pareto-front quality
over NSGA-II across latency, load imbalance, and installation cost
objectives on ITZ datasets. Kondo et al. \[49\] incorporate an
energy-aware cost model into an in-band SDN placement framework,
selectively deactivating relay switches to reduce operational
expenditure while maintaining delay guarantees. The relative
underrepresentation of deployment cost as a primary objective is itself
a research gap: in SG environments, where controller infrastructure must
be provisioned across geographically dispersed substations and DER
sites, the economic dimension of placement decisions is as consequential
as the communication performance dimension, yet it receives
substantially less rigorous treatment in the reviewed literature.

4.  Network Resilience

Network resilience, the capacity of the SDN control plane to maintain
operation under controller failure, is addressed by a methodologically
distinct subset of studies that treat failure coverage as either a
primary placement objective or a hard constraint. Samarji and Salamah
\[13\] propose a GA-based fault-tolerance scheme for wireless SDN that
maintains network stability under controller failure scenarios by
incorporating failure coverage directly into the placement fitness
function. Gholamrezaei et al. \[31\] introduce a reliability-covering
graph model combined with cellular learning automata, guaranteeing
single-point controller-failure coverage while co-optimising energy
consumption. Alqahtani \[35\] evaluates the performance of distributed
controller configurations under failure conditions using a combined
simulation and empirical methodology, demonstrating that distributed
placement sustains control-plane performance, whereas centralised
configurations degrade. Keramati and Mozayani \[48\] address resilience
specifically in the SG context, proposing a neural-network- and
metaheuristic-based backup controller assignment mechanism that reduces
the packet loss rate and backup controller selection overhead during
grid-side failures. Xu et al. \[61\] extend the resilience problem to
multi-domain SDN, proposing a game-enhanced, autonomous fault-recovery
algorithm that achieves fast recovery with minimal migration cost across
domain boundaries. A critical limitation across resilience-focused
studies is the narrow scope of failure models: the majority consider
only single-controller failures, with cascading failure scenarios in
which load is redistributed from a failed controller, triggering
overload in surviving controllers, which are rarely modelled. This
limitation is particularly consequential for SG deployments, where the
failure events most likely to occur during grid disturbances are
correlated rather than independent.

5.  Multi-Objective Co-optimization

A significant and growing proportion of the corpus addresses two or more
performance objectives simultaneously within a unified placement
framework, reflecting the recognition that real SDN deployments require
solutions that are jointly acceptable across latency, load, cost, and
resilience dimensions rather than optimal on any single axis. The
multi-objective GA and PSO variants, NSGA-II \[6\], NSGA-III \[14\],
MOMPA \[51\], and hybrid GA-PSO \[17, 46\], consistently demonstrate
that Pareto-optimal or near-Pareto-optimal solutions exist across the
four objectives and that metaheuristic search is an effective mechanism
for approximating the Pareto front within practical runtimes. The AP-DQN
framework \[63\] jointly optimizes latency, traffic load, and security
level through a deep reinforcement learning policy, demonstrating that
the multi-objective formulation extends naturally to RL-based
approaches. MOOO-RDQN \[64\] improves training stability in
multi-objective deep RL for CPP through dueling networks and multi-step
learning, though cross-topology generalization remains unresolved. The
principal methodological gap in multi-objective CPP is the absence of a
shared Pareto benchmark: each study defines its own objective weights,
reference points, and quality indicators, making it impossible to
determine whether one multi-objective solver genuinely dominates another
across the full trade-off surface without re-implementing both on a
common topology. This gap is structural; it cannot be resolved by any
single study and requires a coordinated community effort to establish
standardized, multi-objective CPP benchmarks analogous to those in the
general evolutionary computation literature.

4.  Dynamic and Distributed Placement Strategies

Addressing RQ3, this subsection examines dynamic and distributed
placement strategies proposed across the included studies to enhance SDN
scalability and responsiveness \[15, 20, 23\], with particular attention
to their applicability in SG environments, where the heterogeneity of
distributed energy resources and the real-time demands of grid
monitoring impose constraints that static placement frameworks cannot
adequately address \[48, 65\]. Static placement solutions, which
optimize controller positions at deployment time and leave assignments
fixed, degrade in quality as traffic patterns shift and network
conditions evolve, a limitation that is particularly acute in SG
deployments, where DER asset availability changes continuously with
generation conditions and demand cycles \[20, 29, 34\]. The reviewed
contributions cluster around four strategic approaches: threshold-based
switch migration \[29, 32, 33, 40, 60\], predictive and learning-based
migration \[34, 58\], distributed multi-controller architectures \[18,
35, 54, 56\], and reinforcement learning-based adaptive placement
**\[**44**,** 59**,** 62-64**\]**.

1.  Threshold-Based Switch Migration

The earliest and most extensively studied class of dynamic placement
strategies in the corpus operates through threshold-driven switch
migration: when a controller\'s load exceeds a predefined threshold, one
or more switches are reassigned to a less-loaded controller to restore
balance. While conceptually straightforward, this approach has generated
a substantial and evolving body of refinement work, motivated by a
fundamental tension between migration responsiveness and migration
overhead. Mokhtar et al. \[32\] introduce Multiple-Level Threshold Load
Balancing, partitioning controller load into graduated levels and
dynamically adjusting migration thresholds, demonstrating better
response time and throughput than fixed-threshold schemes across
distributed SDN configurations. Priyadarsini et al. \[40\] extend this
with an adaptive threshold variant that automatically adjusts boundaries
based on real-time load profiles, reducing human intervention and
increasing responsiveness to traffic changes. Sufiev et al. \[29\]
propose a two-tier clustering architecture in which dynamic switch
clustering at the lower tier produces near-optimal switch-to-controller
assignments without the computational cost of global re-optimization,
demonstrating that hierarchical decomposition can substantially reduce
the overhead of dynamic placement decisions. Xu et al. \[41\] introduce
BalCon and BalConPlus, minimizing load imbalance in distributed SDN
controllers at low computational cost and demonstrating suitability for
resource-constrained deployments. A persistent limitation across
threshold-based approaches is the sensitivity of performance to
threshold configuration. Fixed settings cause either over-migration,
generating excessive control-plane churn and packet loss, or
underutilization, where load imbalances persist below the trigger
boundary. Adekoya et al. \[60\] address this directly with the Improved
Switch Migration Decision Algorithm, which uses controller variance and
average load status to identify underloaded destination controllers
while simultaneously optimizing migration cost and load-balancing
variation, thereby bridging a gap left open by earlier schemes, which
optimized load balance without accounting for migration overhead.

2.  Predictive and Learning-Based Migration

Recent research replaces reactive threshold triggering with predictive
models that anticipate load imbalances before they occur, enabling
proactive migration and avoiding delays in threshold-based correction.
Xiao et al. **\[**58**\]** demonstrate that deep learning load
prediction models, trained on historical data, can reduce migration
costs by 16% and 8% compared to time-sharing and reactive baselines,
respectively, by accurately predicting future load for proactive
reconfiguration. This is especially relevant to SG deployments, where
energy demand exhibits daily and seasonal patterns, making time-series
models such as LSTMs well-suited. Lai et al. \[33\] create a scheduled
migration framework, Time-Sharing Switch Migration, that plans switch
reassignments over time to evenly distribute load and lower controller
congestion, outperforming reactive methods. Even simple time-based
organizational strategies improve outcomes over random reactive
corrections. Forghani et al. \[34\] apply the Krill Herd metaheuristic
algorithm to monitor and proactively migrate switches before overload
thresholds are reached, achieving dynamic load optimization and energy
efficiency. In SG environments, the distinction between predictive and
reactive migration is critical: protection relay coordination and DER
dispatch require millisecond timing, and reactive migration events that
cause delays cannot meet these time constraints. Predictive migration
avoids these delays by acting proactively, making it the preferred
approach for SG-specific SDN deployments.

3.  Distributed Multi-Controller Architectures

A third set of studies examines the placement of multiple controllers in
distributed SDN domains. Their goal is not just to minimize latency or
balance load, but to determine the optimal number, placement, and
partitioning of switch domains to meet all performance objectives. Radam
et al. \[18\] show that a hybrid HSA-PSO framework can find robust
multi-controller placements where standalone optimizers stall, and Radam
et al. \[22\] extend this with a simulated annealing hybrid to avoid
local minima in irregular fitness landscapes. Alqahtani \[35\] assesses
distributed controller performance under failure using simulation and
empirical methods, proving that distributed placement maintains
control-plane performance across various conditions where centralized
setups fail. Yusuf et al. \[56\] focus on ensuring consistency and
interoperability between controllers, demonstrating that a well-designed
placement and coordination model can prevent forwarding loops and black
holes despite controller desynchronization. Ibrahim et al. \[54\]
propose RDMCP-PSO, a reliability-aware swarm-based optimization that
jointly assigns switches and positions controllers under failures,
outperforming standalone baselines in load balancing and fault
tolerance. Xu et al. \[52\] introduce an improved Harris Hawks
optimization for hierarchical multi-controller placement, optimizing
latency, reliability, link-failure coverage, and cost. A common issue in
these contributions is the treatment of inter-controller communication;
the latency and overhead of east-west coordination are often simplified
or ignored, leading to solutions that may perform worse in practice when
these overheads are considered.

4.  Reinforcement Learning-Based Adaptive Placement

The most recent and methodologically distinct cluster of dynamic
placement contributions formulates CPP as a sequential decision problem
and addresses it using reinforcement learning, enabling placement
policies that improve through interaction with a simulated network
environment rather than through population-based search. Ali and
Mohammed \[62\] apply Deep Q-Learning to CPP in SDN-IoT, formulating
controller placement and switch assignment as an MDP and learning a
policy that reduces cumulative end-to-end delay through iterative
interaction with the environment. Farahi et al. \[63\] propose AP-DQN,
an adaptive DQN framework that integrates clustering with deep
reinforcement learning to jointly optimize latency, traffic load, and
security level, with sensitivity analysis confirming the robustness of
the learned policy to different objective weightings. Chen et al. \[64\]
address known deficiencies of standard DQN, namely sample inefficiency
and Q-value overestimation, through MOOO-RDQN, which incorporates
experience replay, dueling networks, and multi-step learning to improve
training stability and solution quality in multi-objective CPP. Yeo et
al. **\[**59**\]** demonstrate that an RL-based switch migration policy
achieves up to 34% improvement in normalized load balancing over
existing schemes by learning the correlation structure between
controller resource types, producing a policy that generalizes better to
non-stationary traffic conditions than threshold-based or fixed-model
predictive strategies. Sirjani et al. **\[**44**\]** combine
reinforcement learning with a novel metaheuristic in the Bedbug-GLA
framework, achieving an 18% improvement in maximum controller load and a
69% reduction in congested controller overload relative to
state-of-the-art baselines, the largest quantified improvement reported
across the corpus for any dynamic placement strategy.

Despite advances, RL-based adaptive placement faces two main issues.
First, cross-topology generalization: RL agents and traffic models
trained on small or fixed topologies perform poorly on unseen structures
and patterns. This is problematic for SG deployments, where topologies
change with new DER assets and traffic varies with weather, demand, and
grid events, not training data. Second, computational cost:
population-based RL needs many interactions to converge, making it
impractical for live networks. These issues show RL-based CPP isn\'t
ready for direct SG deployment. A hybrid approach, combining offline
metaheuristics with online RL, offers the best path forward.

5.  SG Applications

This subsection reviews studies on CPP in SG environments, emphasizing
real-time monitoring, resource coordination, relay timing, and latency,
crucial to modern grid management. Most of the 57 studies treat CPP as a
general SDN issue on ITZ benchmarks, but few focus on SG-specific
communication needs, directly addressing this review\'s core
application.

1.  The Role of SDN Controller Placement in SG

SGs incorporate a diverse range of distributed energy resources, such as
solar panels, wind turbines, battery storage systems, EV charging
infrastructure, and protection relays, across geographically dispersed
topologies, generating continuous streams of monitoring and control data
\[65\]. The SDN control plane in this environment must simultaneously
support three communication tiers with qualitatively different latency
and reliability requirements \[48, 65\]: millisecond-scale protection
functions, where relay coordination timing is non-negotiable;
second-level DER dispatch and coordination, where load-balanced
controller assignment is essential to prevent control-plane congestion
during generation events; and slower but high-volume demand response and
grid state estimation functions, where the placement must scale to the
node counts of real national-grid DER deployments \[48\]. Each tier
imposes distinct demands on controller placement: the protection tier
requires that switch-to-controller latency remain below a hard bound
regardless of control-plane load \[48\]; the dispatch tier requires that
load be sufficiently balanced to prevent controller overload during
simultaneous generation events across DER clusters \[23, 65\]; and the
monitoring tier requires that the placement architecture scales as new
DER assets are commissioned \[36, 65\]. No single placement objective
captures all three simultaneously, which makes multi-objective
formulations, addressing latency, load balance, deployment cost, and
resilience concurrently, structurally necessary for SG-specific CPP \[4,
53, 54\], yet such formulations are largely absent from the SG-oriented
contributions in the reviewed literature, where only two studies \[48,
65\] explicitly situate their experimental designs within SG operational
constraints.

2.  SG-Specific Contributions

Keramati and Mozayani \[48\] provide the most directly SG-targeted
contribution in the corpus, proposing a combined neural-network and
metaheuristic framework for backup-controller assignment in SDN-managed
smart grids. The neural network forecasts the controller to support
proactive backup assignment, while the metaheuristic optimises the
backup controller\'s positioning to minimize packet loss and overhead
during grid failures. Results show reductions in packet loss and
control-plane overhead compared to reactive baselines, demonstrating
that proactive backup placement is viable in SG contexts. However, the
evaluation uses a simplified SG model that doesn\'t capture geographic
distribution, node heterogeneity, or correlated failure modes of a real
grid, and empirical validation on operational infrastructure is lacking.
Qureshi et al. \[65\] address SG scalability by proposing a distributed
SDN model with Elephant-Mice flow classification to manage heterogeneous
traffic from DER assets at larger scales. Results indicate controller
workload and response time can be minimized as DER nodes increase, but
the study is conducted at a smaller scale than real SG deployments,
limiting the scalability claim. Liu et al. address joint placement of
controllers and gateways in an SDN network integrating 5G and satellite
communication, suitable for remote and offshore SG assets where
terrestrial backhaul is unavailable. Their architecture demonstrates
low-latency communication even in complex multi-technology geographies,
though assumptions about satellite integration are acknowledged as
simplified.

3.  SG-Adjacent Contributions

A larger group of studies addresses deployment contexts that share
structural properties with SG environments without explicitly targeting
grid applications. Keshari et al. \[36\] optimize controller placement
for SDN-IoT smart city topologies, a deployment context that shares the
DER heterogeneity and geographic distribution of SG networks and that
the authors identify as directly applicable to SG scenarios. The
clustering and heuristic placement approach demonstrated for smart city
IoT achieves measurable latency and load-balancing improvements over
standard baselines and represents a transferable methodology for SG CPP,
though its transferability has not been empirically validated. Memon et
al. \[46\] evaluate a hybrid GA-PSO framework on a 2000-node NB-IoT
smart city topology (the largest-scale evaluation in the corpus),
demonstrating that the hybrid approach outperforms standalone GA and PSO
simultaneously across latency, load balancing, packet loss, and energy
efficiency objectives. The 2000-node scale approaches the lower bound of
real SG DER deployments in medium-sized national grids, making this one
of the few contributions whose experimental scale is partially
transferable to SG contexts. Kondo et al. \[49\] address energy-aware
controller placement with delay guarantees in in-band SDN, selectively
deactivating relay switches to reduce operational energy costs while
maintaining latency bounds, an objective directly relevant to SG
deployments, where controller infrastructure energy consumption is
itself a grid management concern.

4.  Identified Gaps in SG-Specific CPP Research

The most consequential finding of this subsection is the mismatch
between the strategic importance of SG-specific CPP and the depth of its
treatment in the reviewed literature. Across the 57 included studies,
only two, Keramati and Mozayani \[48\] and Qureshi et al. \[65\],
explicitly situate their contributions within SG environments, and both
evaluate on simplified or small-scale SG topologies without empirical
validation on operational grid infrastructure. Several additional
studies address SG-adjacent contexts, but the transfer of their findings
to real SG deployments is asserted rather than demonstrated. Five
specific gaps emerge from this analysis. First, no included study
evaluates CPP at the node scale of a real national-grid DER deployment,
where the number of controllable assets can reach tens of thousands
across geographically distributed substations, feeder segments, and DER
sites. Second, no included study models the correlated failure modes
characteristic of SG disturbances, where a fault event simultaneously
affects multiple geographically proximate controllers and switches,
leaving the resilience claims of fault-tolerant CPP contributions
untested under the failure conditions most likely to occur in real grid
operations. Third, the millisecond latency constraints of protection
relay coordination are not incorporated as hard constraints in any of
the included CPP formulations, meaning that placement solutions
optimized for average latency minimization may violate protection timing
requirements under loaded control-plane conditions. Fourth, the energy
efficiency of the SDN control plane itself, as distinct from the energy
efficiency of the grid assets it manages, receives attention in only one
included study \[49\], despite its direct relevance to SG operational
cost. Fifth, security and privacy considerations, critical in SG
environments where control-plane compromise can translate directly into
physical grid instability, are addressed peripherally in one study
\[39\] but are absent as joint CPP objectives across the remainder of
the corpus. Together, these five gaps constitute a structured research
agenda for SG-specific CPP that the findings of this review both
motivate and partially inform, and they are developed further in Section
3.5.4.

6.  Performance Metrics

As shown in Table 6, the most recurrent metric across the 57 included
studies is switch-to-controller latency, reported in 46 articles. This
metric directly measures the propagation delay between a network switch
and its assigned SDN controller and is the primary determinant of
control-plane responsiveness in both general SDN deployments and SG
environments where time-critical functions impose hard latency bounds.

**Table 6.** Performance metric categories used across primary studies
on CPP optimization in SDN.

  ---------------------- ------------------------------------- ---------------------
  Metric                 Metrics Included                      Articles

  Switch-to-controller   End-to-end propagation delay,         \[4-6, 12-23, 25-31,
  latency                round-trip time, average controller   33-37, 39, 42, 43,
                         response time, and latency under      45-47, 49-57, 61-64\]
                         failure.                              

  Load balancing         Load variance across controllers,     \[15, 17, 19, 20, 23,
                         switch load balancing ratio,          27-30, 32-34, 36, 38,
                         controller utilisation, congestion    40-42, 44-46, 48,
                         rate, load imbalance index            58-60, 63-65\]

  Network resilience     Fault tolerance coverage, backup      \[4, 5, 13, 14, 18,
                         controller availability, failure      22, 25, 26, 31, 35,
                         recovery time, packet loss rate under 39, 43, 48, 52-56,
                         controller failure                    61-63\]

  Deployment cost        Controller installation cost, number  \[4, 12, 14, 21, 24,
                         of controllers deployed, and          37, 41, 43, 47,
                         infrastructure provisioning cost      49-51, 55, 57, 60\]

  Convergence behavior   Algorithm convergence speed, number   \[6, 14, 16-20, 22,
                         of iterations to near-optimal         34, 42, 50, 51,
                         solution, computational runtime       53-55, 62-64\]

  Migration cost and     Number of switch migrations,          \[29, 30, 32, 33, 38,
  overhead               migration frequency, and              40, 41, 58-60\]
                         control-plane disruption during       
                         reassignment                          

  Energy efficiency      Controller energy consumption, switch \[34, 37, 46, 47, 49,
                         deactivation savings, operational     51\]
                         power cost                            

  Scalability            Performance retention at increasing   \[6, 15, 18, 35, 36,
                         network scale, node count at which    46, 65\]
                         quality degrades                      
  ---------------------- ------------------------------------- ---------------------

Switch-to-controller latency is reported in 46 of 57 studies, making it
the most common CPP metric. Its prevalence highlights the importance of
propagation delays in SDN operations: each control decision involves a
round-trip between switch and controller, and poor controller placement
adds latency to all interactions. The metric appears as average,
worst-case, and failure-condition latency, limiting direct comparison
across studies even with same topology benchmarks. Load balancing
appears in 27 studies as a primary objective or outcome metric, measured
via controller load variance, imbalance ratio, and the proportion of
controllers above congestion thresholds. The varied load metrics, such
as the number of switches, control traffic volume, and CPU utilization,
highlight the lack of a standard definition. This heterogeneity means
load-balance improvements aren\'t directly comparable across studies,
even with the same algorithms and topology. Network resilience is
studied in 21 studies, measured by fault-tolerance coverage,
backup-controller availability, failure-recovery time, and packet-loss
rate during failures. Resilience metrics vary with topology, backup
controllers, and failure type, making them highly context dependent.
Deployment cost appears in 15 studies, with most measured either as the
number of controllers deployed or as a composite installation cost
function. Its relatively low frequency reflects the structural tendency
of simulation-based CPP studies to treat cost as a secondary constraint
rather than a primary objective, and the absence of a generic cost model
that transfers across deployment contexts.

Convergence, indicating algorithm speed and stability in near-optimal
solutions, appears in 18 studies, mainly those introducing new
metaheuristics or comparing algorithm types. Migration cost and overhead
are reported in 10 studies, mostly in dynamic placement and switch
migration. The energy efficiency of the control plane, separate from
grid assets, is examined in only 6 studies, despite its importance to SG
costs. Scalability, the ability to maintain placement quality as the
network grows, is explicitly measured in 7 studies, a small number given
its significance as a key open challenge for national-grid DERs
mentioned in Section 5. Where explicitly quantified in primary studies,
the three confirmed numerical performance figures span load-balancing
improvements of 18% to 69% **\[**44**\]**, migration cost reductions of
8% to 16% **\[**58**\]**, and load-balancing gains of up to 34%
**\[**59**\]**. The remaining studies report comparative improvements
relative to named baselines but do not provide normalized figures. The
overall picture that emerges from Table 6 is one of metric
fragmentation: the CPP literature has converged on a small set of core
objectives but has not converged on how to measure, report, or compare
them. This is the single most consequential barrier to systematic
synthesis across the corpus and the most tractable target for a
community-level standardization effort.

4.  Discussion

The systematic analysis of the 57 included studies revealed significant
patterns in metaheuristic algorithm development, performance objective
coverage, dynamic placement strategy design, and the application of
advanced computational techniques to CPP in SDN. The results are
organised according to the four established research questions,
providing a stratified view of the state of the art and identifying the
gaps that most consequentially limit the field\'s progress toward
practical SG deployment.

Regarding RQ1, the analysis of the 57 primary studies confirms that
metaheuristic optimisation has become the dominant computational
paradigm for CPP, with GA, PSO, and ACO collectively accounting for most
algorithmic contributions. Of the 57 included studies, 38 (66.7%) apply
a metaheuristic algorithm as the primary solution mechanism, while a
further 12 (21.1%) combine metaheuristic components with reinforcement
learning, game-theoretic models, or deep learning in hybrid frameworks.
The most significant recent development is the shift from
single-algorithm applications to hybrid combinations that exploit the
complementary strengths of multiple methods: GA-PSO hybrids \[17, 46\],
HSA-PSO \[18\], and RL-metaheuristic combinations **\[**44**\]**
consistently outperform their standalone counterparts across combined
CPP objectives. The largest quantified improvement in the corpus, an 18%
gain in maximum controller load and a 69% reduction in congested
controller overload, was reported by Sirjani et al. **\[**44**\]** was
achieved by a hybrid RL-metaheuristic framework, reinforcing the
trajectory towards combined approaches. However, a significant
methodological divergence was observed in hyperparameter reporting: of
the 38 primary metaheuristic studies, fewer than half provided complete
details on population size, convergence criteria, or sensitivity
analysis across topologies, which substantially limits the replicability
of reported results and the transferability of algorithm configurations
to new deployment contexts.

The analysis of RQ2 reveals that switch-to-controller latency is the
most universally addressed performance objective, appearing in 46 of the
57 included studies (80.7%), while load balancing is addressed in 27
studies (47.4%), network resilience in 21 (36.8%), and deployment cost
in only 15 (26.3%). This distribution reflects a structural imbalance in
the field: latency is straightforward to model and measure in
simulation, while deployment cost requires infrastructure assumptions
that are difficult to generalise, and network resilience requires
failure models whose complexity most simulation frameworks do not
support at scale. A notable finding is that multi-objective
co-optimisation, which simultaneously addresses two or more performance
dimensions within a unified placement framework, is present in 29 of the
57 studies (50.9%), confirming that the field has moved beyond
single-objective formulations. However, the absence of a shared Pareto
benchmark means that cross-study comparison of multi-objective results
remains infeasible: each study defines its own objective weights,
reference points, and quality indicators, making it impossible to
determine whether one solver genuinely dominates another across the full
trade-off surface without re-implementation on a common topology. The
three confirmed quantitative results in the corpus, load balancing
improvements of 18% to 69% **\[**44**\]**, migration cost reductions of
8% to 16% **\[**58**\]**, and load balancing gains of up to 34%
**\[**59**\]**, all concern load balancing rather than latency or
resilience, which reflects both the relative maturity of load balancing
evaluation methodology and the relative immaturity of standardised
resilience and cost benchmarks.

Regarding RQ3, the analysis identifies four strategic clusters in
dynamic and distributed placement contributions: threshold-based switch
migration, predictive and learning-based migration, distributed
multi-controller architectures, and reinforcement learning-based
adaptive placement. Of the 57 included studies, 19 (33.3%) address
dynamic or distributed placement as a primary contribution, with the
remainder treating placement as a static optimisation problem. This
proportion underrepresents the operational reality of SG deployments,
where traffic patterns, DER asset availability, and grid topology change
continuously, rendering static placement solutions suboptimal within
hours of deployment. Among the dynamic placement studies, reinforcement
learning-based approaches demonstrate the strongest quantitative
results. Yeo et al. **\[**59**\]** achieve up to 34% improvement in
normalised load balancing, and Xiao et al. **\[**58**\]** reduce
migration cost by 16% relative to time-sharing baselines, but these
approaches face two unresolved structural limitations. First,
cross-topology generalisation: all RL-based placement agents in the
corpus were trained on fixed topologies, and none demonstrated sustained
performance when applied to network structures not seen during training.
Second, training cost: none of the RL-based studies reported the
computational cost of policy training alongside placement quality
results, making it impossible to assess the practical feasibility of
deploying these approaches in operational networks. For SG environments
specifically, where control-plane topology evolves as DER assets are
commissioned and decommissioned, both limitations are disqualifying for
direct deployment without further methodological development.

Regarding research gaps and future directions, five recurring
limitations emerge inductively from the limitations sections of the 57
included studies and from systematic absences in the corpus. First,
operational-scale empirical validation is absent: of the 57 included
studies, 54 (94.7%) rely exclusively on simulation, and none evaluate
CPP on a real SDN deployment at the node scale of a national-grid DER
infrastructure. Second, SG-specific contributions are critically
underrepresented: only two studies \[48, 65\] explicitly situate their
contributions within SG environments, and both evaluate on simplified
topologies that do not capture the geographic distribution, node
heterogeneity, or correlated failure modes of real grid deployments.
Third, shared benchmarking standards do not exist: the heterogeneity of
topologies, baseline definitions, and performance metrics across the
corpus makes quantitative cross-study comparison unreliable, and no
study proposes or adopts a standardised CPP evaluation suite analogous
to those available in the broader optimisation literature. Fourth,
correlated failure modelling is absent: no included study models the
cascading or geographically correlated controller failures most likely
to occur during SG disturbances, meaning that resilience claims are
tested only against the most benign failure scenarios. Fifth, joint
optimisation of security, privacy, and placement is nascent: security
constraints are incorporated in one study \[39\] and privacy
considerations in none, even though a control-plane compromise in an
SDN-managed SG can translate directly into physical grid instability.
Collectively, these five gaps define a structured and actionable
research agenda for the field and addressing them, particularly through
large-scale empirical validation on real SG infrastructure and the
establishment of shared CPP benchmarks, would substantially advance the
practical deploy ability of metaheuristic CPP methods in next-generation
energy networks.

5.  Challenges and Future Directions

The review identifies gaps in CPP research and suggests future
directions. Of 57 studies, most rely on simulations, with none testing
in real-world deployments within a national grid DER infrastructure.
While metaheuristic optimization has advanced SDN controller placement,
practical application in SG environments is incomplete. Five main
challenges with specific implications are noted, emphasizing the need
for real-world validation. Future research should test CPP algorithms on
real SDN test beds like Mininet, ONOS, or OpenDaylight, and in pilot
grid deployments, as without this transition, deploy ability remains
uncertain. A major challenge is the lack of shared evaluation standards
across CPP studies. Different network topologies, comparators, failure
models, and metrics make comparisons unreliable and hinder accurate
assessment of algorithms. While ITZ datasets offer some common ground,
they lack traffic models, failure scenarios, reporting standards, and
SG-specific structures. The community should develop a standardized CPP
benchmarking suite with common topologies, failure models, and reporting
conventions for metrics like latency, load balancing, cost, and
resilience, similar to benchmarks in evolutionary computation and
network optimization.

The literature highlights hybrid algorithms as the most promising for
future CPP research. Single-method GA, PSO, and ACO have maxed out
performance on standard topologies, while hybrid combos like GA-PSO
\[17, 46\], HSA-PSO \[18\], RL-metaheuristic **\[**44**\]** and
multi-objective deep RL \[63, 64\] outperform on combined CPP
objectives. Future work should explore the underlying design principles:
which components aid exploration versus exploitation, how to schedule
transitions, and how to develop parameter-robust hybrids that need no
problem-specific tuning. A promising approach is integrating offline
metaheuristic optimization for initial placements with online
reinforcement learning for dynamic adjustments, in a two-stage framework
suited to the evolving control-plane topology of SG deployments.

The most strategic gap in this review is the underrepresentation of
SG-specific contributions. Only two of 57 studies explicitly address CPP
in SG environments \[48, 65\] both use simplified topologies that omit
geographic distribution, node heterogeneity, correlated failure modes,
or the multi-tier communication needs of real grid deployments. Future
research should develop SG-specific CPP formulations that incorporate
the three communication tiers of the SG control plane, protection relay
coordination under millisecond constraints, DER dispatch under
second-level constraints, and grid monitoring under minute-level
constraints, treating these as separate yet joint objectives. These
should be tested on topology models based on real grid data, such as
IEEE 118- or 300-bus systems, with realistic DER and communication
infrastructure. Grid operators and regulators should be involved to
ensure CPP reflects real operational priorities and failure modes, not
just simplified SDN simulations.

Security and privacy issues are underexplored in the CPP literature:
only one study \[39\] considers security constraints, and none address
privacy, despite the risk that a control-plane breach in an SDN-managed
SG could cause physical grid instability by affecting protection relay
coordination or DER dispatch. Future research should develop CPP models
that include adversarial robustness for placement, minimizing the impact
of targeted attacks on control-plane availability, and explore privacy
concerns related to centralized controller visibility into grid data.
Resilience modelling needs significant advancement: no current study
models cascading or geographically linked controller failures, which are
likely during SG disturbances when a single event can impact multiple
controllers and switches across a region. Future work should incorporate
correlated failure models based on geographic proximity and topology,
evaluating placement quality under these conditions instead of the
single-controller failure scenarios common today.

This review highlights the potential of metaheuristic techniques to
tackle the computational complexity of CPP in SDN. However, more work is
needed to make these solutions practical for SG environments. Progress
depends on empirical validation, standard evaluation benchmarks, hybrid
algorithms that combine offline and online methods, and SG-specific
models that address communication needs and failure dynamics. Achieving
this requires collaboration among researchers, SDN engineers, grid
operators, and regulators, which this review encourages and supports.

6.  Threats to Validity

The validity of these findings is threatened by methodological choices
in search strategy, study selection, data extraction, and thematic
synthesis. These threats are transparently reported per SLR guidelines
\[10\] and categorised into four validity dimensions: construct,
internal, external, and conclusion.

1.  Construct Validity

Construct validity assesses whether the search strategy and selection
criteria effectively capture relevant literature aligned with research
questions. The main issue is search-string completeness: it was based on
PICOC terms covering four performance objectives and five algorithm
families in CPP research, but studies using different terminology, like
referring to controller positioning as network virtualization
management, or using algorithm names not included, could be missed. To
mitigate this, the search string included specific algorithm names and
broader terms such as \"metaheuristic\" and \"evolutionary algorithm,\"
across six major SDN and optimization databases. Another concern is
limiting the corpus to peer-reviewed journal articles; conference
papers, important in early CPP research, were excluded for
methodological reasons, thereby improving quality but possibly causing
recency bias, since 2019 metaheuristic CPP research has mainly shifted
to journals.

2.  Internal Validity

Internal validity concerns how study selection, data extraction, and
thematic classification are conducted to avoid systematic error and
bias. The main threat is selection bias: despite predefined criteria
during abstract and full-text screening, distinguishing articles that
improve CPP from those that only relate to it, such as SDN traffic
engineering or general network optimisation, requires judgement. To
address this, exclusion decisions were recorded for transparency.
Another threat is data-extraction consistency: performance figures were
taken as reported without normalisation, and variation across 57 studies
in baseline comparators, topology scales, and metric means the values
reflect heterogeneous conditions. This was mitigated by not performing a
meta-analysis and by documenting baselines in Table 5. The third threat
is the single-reviewer process, which risks errors and inconsistencies.
A check on a random subset was conducted to reduce this risk.

3.  External Validity

External validity assesses how well this review\'s findings extend
beyond the 57 studies to the broader CPP research and real-world SDN
deployments. A key threat is publication bias, where studies showing
positive results are more likely to be published than those with null or
negative results. This overrepresents the success of algorithms and may
overstate the typical performance gains of metaheuristic CPP methods.
Including studies that acknowledge limitations and conditions for
underperformance helps mitigate this. Another threat stems from the
simulation-heavy methodology; 94.7% of studies rely solely on
simulation, which may not translate to real SDN deployments with
hardware heterogeneity and traffic variability. Lastly, the review\'s
timeframe spans 2018-2026, meaning recent developments after this period
are not included, and ongoing advances may necessitate updates in two to
three years.

4.  Reliability

Reliability concerns the reproducibility of the review process and its
results. Although the search strings, databases, inclusion and exclusion
criteria, application of the PICOC framework, and data extraction
methods were thoroughly documented and systematically followed, some
interpretation was required when categorizing algorithms, classifying
thematic contributions, and determining whether SG-specific constraints
were present in each study. To enhance reliability, all classification
decisions were based solely on information explicitly reported in the
primary studies. The full justification for the selection process is
shown in Table 3, and the complete search string, including its Boolean
structure and terms, is detailed in Section 2.3, enabling independent
replication. However, alternative interpretations of borderline cases
remain possible, and different reviewers might reach slightly different
classifications in a few instances.

7.  Conclusion

This review analyzed metaheuristic optimization techniques for the CPP
in SDN, focusing on SG environments. A systematic search across six
databases (Elsevier, Springer, IEEE Xplore, Wiley, MDPI, and Hindawi)
for peer-reviewed journals from 2018 to 2026 yielded 57 primary studies.
These were examined considering four research questions concerning
algorithm development, performance goals, dynamic placement, and
existing gaps. The core algorithms remain GA, PSO, and ACO, but the most
notable performance improvements come from hybrid methods like GA-PSO,
HSA-PSO, and RL-based pairings, which better address latency, load, and
resilience than individual algorithms. The most significant reported
improvement was an 18% increase in maximum controller load and a 69%
reduction in the number of overloaded controllers, achieved through a
hybrid RL-metaheuristic framework. This represents the current
performance ceiling, achieved by crossing different algorithm families.
Latency is the dominant performance metric; 46 out of 57 studies measure
it. Despite its importance for real deployments, deployment cost is a
feature in fewer than one-third of studies. About half utilize
multi-objective frameworks, indicating progress, but without shared
Pareto benchmarks, results remain difficult to compare. Dynamic
placement methods are categorized into four types: threshold-based
migration, predictive migration, distributed multi-controller
architectures, and RL-based adaptive placement. RL methods show the best
performance, with up to 34% improvement in normalized load balancing and
a 16% reduction in migration costs compared to time-sharing baselines,
though they struggle to generalize to unseen topologies. In SG
environments, where network topology constantly changes due to asset
management, this limitation is significant. Five key gaps are
identified: no studies validate at the node level within real
national-grid DER deployments; only two studies target SG environments,
both using simplified topologies; there are no shared benchmarks for
topology, failure scenarios, or metrics; failures during actual grid
disturbances (correlated failures) are not modelled; and
security/privacy concerns are only marginally considered, despite their
critical importance. The review offers four main contributions: a
synthesis of 57 studies on metaheuristic CPP, covering a broader and
more recent scope than previous reviews; a thematic map with six
dimensions, detailed in Tables 3-6; an analysis of five SG application
areas where placement directly impacts operations; and a research agenda
based on identified gaps rather than speculation. Limitations include
the exclusion of conference work, reliance on simulation environments
that don't fully replicate real networks, potential inconsistencies
arising from single-reviewer data extraction, and a cutoff date that
omits recent research. While metaheuristic approaches, especially
hybrids and multi-objective frameworks, perform well at simulation
scale, real-world testing on actual infrastructure, topologies, and
failure conditions remains to be done. The five gaps outlined in Section
4 specify where future work should focus.

**Author Contributions:** Ammar Abdulateef Hadi: Conceptualisation,
Methodology, Investigation, Data curation, Formal analysis,
Visualisation, Writing, original draft; Mohd Ezanee Bin Rusli:
Supervision, Validation, review and editing; Salman Yussof: Supervision,
Validation, Writing-review and editing; All authors have read and agreed
to the published version of the manuscript.

**Data Availability Statement:** The data supporting the findings of
this review are contained within the article itself. The complete list
of 57 included studies, together with their venue quality indicators,
inclusion criteria classifications, methodological characterisations,
and reported performance outcomes, is presented in Tables 3 through 6.
The Boolean search string applied across all six databases is documented
in Table 1. The inclusion and exclusion criteria governing study
selection are specified in Table 2. The article selection process,
including record counts at each screening stage, is recorded in the
PRISMA flow diagram in Figure 2. No external datasets were generated or
analysed during this review. The primary studies on which the synthesis
is based are fully cited in the reference list and are available through
their respective publishers.

**Acknowledgements:** The authors would like to thank Universiti Tenaga
Nasional (UNITEN), Malaysia, for providing the institutional support and
research facilities that enabled this work. The first author also
acknowledges the Scientific Research Commission (SRC) in Baghdad, Iraq,
for its continued support throughout this study. During the preparation
of this manuscript, the authors used Claude (Sonnet 4.6) for
orthographic correction and minor language improvements. Following the
use of this tool, all content was reviewed and edited by the authors,
who take full responsibility for the accuracy and integrity of the final
published version.

**Conflicts of Interest:** The authors declare no conflicts of interest.

References

1\. Das, T., V. Sridharan, and M. Gurusamy, *A survey on controller
placement in SDN.* IEEE communications surveys & tutorials, 2019.
**22**(1): p. 472-503.

2\. Velasquez, W., G.Z. Moreira-Moreira, and M.S. Alvarez-Alvarado,
*Smart grids empowered by software-defined network: A comprehensive
review of advancements and challenges.* IEEE Access, 2024. **12**: p.
63400-63416.

3\. Keramati, M. and N. Mozayani. *An intelligent controller assignment
method for QOS and reliability improvement in SDN-smart grid*. in *2024
20th CSI International Symposium on Artificial Intelligence and Signal
Processing (AISP)*. 2024. IEEE.

4\. Jalili, A., et al., *Multi criteria analysis of controller placement
problem in software defined networks.* Computer Communications, 2019.
**133**: p. 115-128.

5\. Singh, A.K., et al., *Heuristic approaches for the reliable SDN
controller placement problem.* Transactions on Emerging
Telecommunications Technologies, 2020. **31**(2): p. e3761.

6\. Jalili, A., M. Keshtgari, and R. Akbari, *Optimal controller
placement in large scale software defined networks based on modified
NSGA-II.* Applied Intelligence, 2018. **48**(9): p. 2809-2823.

7\. Sahoo, S., S.P. Sahoo, and M.R. Kabat, *A pragmatic review of QoS
optimisations in IoT driven networks.* Wireless Personal Communications,
2024. **137**(1): p. 325-366.

8\. Mourtzis, D. and J. Angelopoulos, *Reactive power optimization based
on the application of an improved particle swarm optimization
algorithm.* Machines, 2023. **11**(7): p. 724.

9\. Ebadinezhad, S., *DEACO: Adopting dynamic evaporation strategy to
enhance ACO algorithm for the traveling salesman problem.* Engineering
Applications of Artificial Intelligence, 2020. **92**: p. 103649.

10\. Kitchenham, B., *Procedure for undertaking systematic reviews.*
Computer science department, Keele University (TRISE-0401) and National
ICT Australia ltd (0400011T. 1), joint technical report, 2004. **33**.

11\. Petticrew, M. and H. Roberts, *Systematic reviews in the social
sciences: A practical guide*. 2008: John Wiley & Sons.

12\. Zahmatkesh, A., C.-H. Lung, and T. Kunz, *Controller placement in
software-defined multihop wireless networks: Optimal solution and
GA-based approximation.* Mobile Networks and Applications, 2022.
**27**(3): p. 1311-1326.

13\. Samarji, N. and M. Salamah, *A fault tolerance metaheuristic‐based
scheme for controller placement problem in wireless software‐defined
networks.* International Journal of Communication Systems, 2021.
**34**(4): p. e4624.

14\. Adekoya, O. and A. Aneiba, *An adapted nondominated sorting genetic
algorithm III (NSGA-III) with repair-based operator for solving
controller placement problem in software-defined wide area networks.*
IEEE Open Journal of the Communications Society, 2022. **3**: p.
888-901.

15\. Huang, V., et al., *A scalable approach to SDN control plane
management: High utilization comes with low latency.* IEEE Transactions
on Network and Service Management, 2020. **17**(2): p. 682-695.

16\. Zhang, Q., et al., *A new quantum particle swarm optimization
algorithm for controller placement problem in software-defined
networking.* Computers and Electrical Engineering, 2021. **95**: p.
107456.

17\. Liao, L., et al., *Genetic algorithms with variant particle swarm
optimization based mutation for generic controller placement in
software-defined networks.* Symmetry, 2021. **13**(7): p. 1133.

18\. Radam, N.S., S.T.F. Al-Janabi, and K.S. Jasim, *Multi-controllers
placement optimization in SDN by the hybrid HSA-PSO algorithm.*
Computers, 2022. **11**(7): p. 111.

19\. Frdiesa, M., *A controller placement algorithm using ant colony
optimization in software-defined network.* International Journal of
Wireless Information Networks, 2024. **31**(2): p. 142-154.

20\. Li, C., K. Jiang, and Y. Luo, *Dynamic placement of multiple
controllers based on SDN and allocation of computational resources based
on heuristic ant colony algorithm.* Knowledge-Based Systems, 2022.
**241**: p. 108330.

21\. Llerena, Y.P. and P.R. Gondim, *SDN-controller placement for D2D
communications.* IEEE Access, 2019. **7**: p. 169745-169761.

22\. Radam, N.S., S.T.F. Al-Janabi, and K.S. Jasim, *Using
metaheuristics (sa-mcsdn) optimized for multi-controller placement in
software-defined networking.* Future Internet, 2023. **15**(1): p. 39.

23\. Yang, K., et al., *Multi-controller placement for load balancing in
SDWAN.* IEEE Access, 2019. **7**: p. 167278-167289.

24\. Liu, J., et al., *Joint placement of controllers and gateways in
SDN-enabled 5G-satellite integrated network.* IEEE Journal on Selected
Areas in Communications, 2018. **36**(2): p. 221-232.

25\. Dvir, A., Y. Haddad, and A. Zilberman, *The controller placement
problem for wireless SDN.* Wireless Networks, 2019. **25**(8): p.
4963-4978.

26\. Aravind, P., G.P. Saradhi Varma, and P.V.G.D. Prasad Reddy,
*Simulated annealing based optimal controller placement in software
defined networks with capacity constraint and failure awareness.*
Journal of King Saud University - Computer and Information Sciences,
2022. **34**(8, Part B): p. 5721-5733.

27\. Ramya, G. and R. Manoharan, *Enhanced optimal placements of
multi-controllers in SDN.* Journal of Ambient Intelligence and Humanized
Computing, 2021. **12**(7): p. 8187-8204.

28\. SHI, J., et al., *Multi-controller placement strategy based on
latency and load in software defined network.* 电子与信息学报, 2019.
**41**(8): p. 1869-1876.

29\. Sufiev, H., et al., *Dynamic SDN Controller Load Balancing.* Future
Internet, 2019. **11**(3): p. 75.

30\. Hu, T., et al., *EASM: Efficiency-aware switch migration for
balancing controller loads in software-defined networking.* Peer-to-Peer
Networking and Applications, 2019. **12**(2): p. 452-464.

31\. Gholamrezaei, R., G. Mirjalily, and S. Emadi, *Reliable controller
placement in software-defined networks using reliability covering graph
and irregular cellular learning automata.* International Journal of
Communication Systems, 2022. **35**(4): p. e5056.

32\. Mokhtar, H., et al., *Multiple-level threshold load balancing in
distributed SDN controllers.* Computer Networks, 2021. **198**: p.
108369.

33\. Lai, W.K., et al., *TSSM: Time-Sharing Switch Migration to Balance
Loads of Distributed SDN Controllers.* IEEE Transactions on Network and
Service Management, 2022. **19**(2): p. 1585-1597.

34\. Forghani, M., M. Soltanaghaei, and F. Zamani Boroujeni, *Dynamic
optimization scheme for load balancing and energy efficiency in
software-defined networks utilizing the krill herd meta-heuristic
algorithm.* Computers and Electrical Engineering, 2024. **114**: p.
109057.

35\. Alqahtani, A.S., *Performance computation and implementation of
distributed controllers for reliable software-defined networks.* The
Journal of Supercomputing, 2021. **77**(11): p. 12790-12800.

36\. Keshari, S.K., V. Kansal, and S. Kumar, *An intelligent way for
optimal controller placements in software-defined--IoT networks for
smart cities.* Computers & Industrial Engineering, 2021. **162**: p.
107667.

37\. Killi, B.R., R. Tripathi, and V.R. Chintapalli, *Sequential game
theory based multi criterion network partitioning for controller
placement in software defined wide area networks.* Computer
Communications, 2023. **212**: p. 298-312.

38\. Sahoo, K.S., et al., *ESMLB: Efficient Switch Migration-Based Load
Balancing for Multicontroller SDN in IoT.* IEEE Internet of Things
Journal, 2020. **7**(7): p. 5852-5860.

39\. Yi, P., et al., *SQHCP: Secure-aware and QoS-guaranteed
heterogeneous controller placement for software-defined networking.*
Computer Networks, 2021. **185**: p. 107740.

40\. Priyadarsini, M., et al., *An adaptive load balancing scheme for
software-defined network controllers.* Computer Networks, 2019. **164**:
p. 106918.

41\. Xu, Y., et al., *Dynamic Switch Migration in Distributed
Software-Defined Networks to Achieve Controller Load Balance.* IEEE
Journal on Selected Areas in Communications, 2019. **37**(3): p.
515-529.

42\. Zheng, H., et al., *Application of improved ant colony algorithm in
load balancing of software-defined networks.* The Journal of
Supercomputing, 2023. **79**(7): p. 7438-7460.

43\. Khojand, M., et al., *Controller placement in SDN using game theory
and a discrete hybrid metaheuristic algorithm.* The Journal of
Supercomputing, 2024. **80**(5): p. 6552-6600.

44\. Sirjani, M.S., et al., *Controller placement in software-defined
networks using reinforcement learning and metaheuristics.* Cluster
Computing, 2025. **28**(10): p. 660.

45\. Boudi, R., M. Lalou, and N. Bouchemal, *PSO-HSL: A controller
placement strategy using PSO with heterogeneous switch load awareness in
SD-IoT.* Cluster Computing, 2025. **28**(15): p. 977.

46\. Memon, S.A., et al., *Hybrid GA-PSO Optimization for Controller
Placement in Large-Scale Smart City IoT Networks.* Sensors, 2025.
**25**(23): p. 7119.

47\. Mohanty, S. and B. Sahoo, *Energy-Efficient Controller Placement in
Software-Defined Networks: A Heuristic Approach.* Arabian Journal for
Science and Engineering, 2025. **50**(23): p. 20285-20316.

48\. Keramati, M. and N. Mozayani, *Neural network and meta
heuristic-based method for backup controller assignment in SDN-Smart
grid.* Telecommunication Systems, 2025. **89**(1): p. 5.

49\. Kondo, T., et al., *Energy-Aware Controller Placement With Delay
Guarantees for In-Band SDN.* International Journal of Network
Management, 2026. **36**(1): p. e70036.

50\. Kazemian, M.M. and M. Mirabi, *Controller placement in software
defined networks using multi-objective antlion algorithm.* The Journal
of Supercomputing, 2022. **78**(4): p. 5626-5649.

51\. firouz, N., et al., *A Hybrid Multi-objective Algorithm for
Imbalanced Controller Placement in Software-Defined Networks.* Journal
of Network and Systems Management, 2022. **30**(3): p. 51.

52\. Xu, H., X. Chai, and H. Liu, *A Multi-Controller Placement Strategy
for Hierarchical Management of Software-Defined Networking.* Symmetry,
2023. **15**(8): p. 1520.

53\. Singh, G.D., et al., *A novel framework for capacitated SDN
controller placement: Balancing latency and reliability with PSO
algorithm.* Alexandria Engineering Journal, 2024. **87**: p. 77-92.

54\. Ibrahim, A.A.Z., et al., *Reliability-aware swarm based
multi-objective optimization for controller placement in distributed SDN
architecture.* Digital Communications and Networks, 2024. **10**(5): p.
1245-1257.

55\. Mohanty, S. and B. Sahoo, *Metaheuristic algorithms for capacitated
controller placement in software defined networks considering failure
resilience.* Concurrency and Computation: Practice and Experience, 2024.
**36**(24): p. e8254.

56\. Yusuf, M.N., et al., *Distributed Controller Placement in
Software-Defined Networks with Consistency and Interoperability
Problems.* Journal of Electrical and Computer Engineering, 2023.
**2023**(1): p. 6466996.

57\. Fellah, S. and K. Fellah, *Controller Placement Approach with
Criteria Balance in SDN networks.* Journal of High Speed Networks, 2024.
**30**(4): p. 497-516.

58\. Xiao, J., et al., *Load balancing strategy for SDN multi-controller
clusters based on load prediction.* The Journal of Supercomputing, 2024.
**80**(4): p. 5136-5162.

59\. Yeo, S., et al., *Achieving Balanced Load Distribution with
Reinforcement Learning-Based Switch Migration in Distributed SDN
Controllers.* Electronics, 2021. **10**(2): p. 162.

60\. Adekoya, O., A. Aneiba, and M. Patwary, *An Improved Switch
Migration Decision Algorithm for SDN Load Balancing.* IEEE Open Journal
of the Communications Society, 2020. **1**: p. 1602-1613.

61\. Xu, T., et al., *A Game Model and Fault Recovery Algorithm for SDN
Multi-Domain.* Sensors, 2025. **25**(1): p. 164.

62\. Ali, J. and J. Mohammed, *Effective controller placement in
software-defined Internet-of-Things leveraging deep Q-learning (DQL).*
Computers, Materials, & Continua, 2024. **81**(3): p. 4015.

63\. Farahi, R., et al., *AP-DQN: A novel approach for controller
placement in software-defined networks using deep reinforcement
learning.* Results in Engineering, 2026. **29**: p. 109631.

64\. Chen, J., et al., *MOOO-RDQN: A deep reinforcement learning based
method for multi-objective optimization of controller placement and
traffic monitoring in SDN.* Journal of Network and Computer
Applications, 2025. **242**: p. 104253.

65\. Qureshi, K.N., R. Hussain, and G. Jeon, *A Distributed Software
Defined Networking Model to Improve the Scalability and Quality of
Services for Flexible Green Energy Internet for Smart Grid Systems.*
Computers & Electrical Engineering, 2020. **84**: p. 106634.
