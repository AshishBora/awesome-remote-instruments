# Awesome Remote Instruments [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated, cross-disciplinary catalog of **real, physical scientific instruments and hardware testbeds** that anyone—or any researcher—can operate, program, or schedule remotely over the internet **for free** to run authentic experiments and make genuinely new scientific discoveries.

**52 instruments & facilities** across **9 disciplines** · **16** with direct/self-serve access (Tier A) · **31** with programmatic/API/code interfaces

*(Auto-generated from [`instruments.json`](instruments.json) — see [`CONTRIBUTING.md`](CONTRIBUTING.md) to add an instrument!)*

## Inclusion Criteria

- **Real physical hardware only:** Pure software simulations (e.g., PhET, LabXchange) and passive-only archival data portals (where you cannot steer, schedule, or trigger an instrument) are excluded.
- **Genuinely free access:** Every entry offers either a permanently free public/community tier, free academic/educational access, or 100% fee-waived non-proprietary research access (where results are published openly).
- **Discovery-capable:** Suitable for generating genuinely new experimental data, measurements, or publications.

## Access-Tier Key

| Tier | Label | How Access Works |
| :--- | :--- | :--- |
| **A** | **Direct / Self-Serve** | Register an account (or no login) and immediately book time, queue jobs, or steer hardware via web UI, Python API, or CLI. |
| **B** | **Lightweight Application / Academic** | Free for researchers, educators, students, or citizen scientists via a short project request, course enrollment, or institutional email. |
| **C** | **Open-Science Proposal (User Facility)** | World-class national/international facilities where instrument time is **100% free** for non-proprietary, publishable research via peer-reviewed proposals (supporting remote operation, queue scheduling, or mail-in samples). |

## Contents

- [Radio & Optical Astronomy](#radio-optical-astronomy) (12)
- [Quantum Computing & Quantum Hardware (Real QPUs)](#quantum-computing-quantum-hardware-real-qpus) (6)
- [Plasma Physics, Fusion, Nuclear, Particle & High-Power Lasers](#plasma-physics-fusion-nuclear-particle-high-power-lasers) (7)
- [Synchrotrons, Neutron Sources & Materials / Chemistry](#synchrotrons-neutron-sources-materials-chemistry) (6)
- [Biology, Structural Biology, Microscopy & Wetware Neuroscience](#biology-structural-biology-microscopy-wetware-neuroscience) (5)
- [Neuromorphic Computing & Brain-Inspired Hardware](#neuromorphic-computing-brain-inspired-hardware) (2)
- [Space, Orbital Testbeds & Ionospheric Science](#space-orbital-testbeds-ionospheric-science) (5)
- [Robotics & Cyber-Physical Systems](#robotics-cyber-physical-systems) (2)
- [Wireless, RF, IoT, Networking & Bare-Metal Systems](#wireless-rf-iot-networking-bare-metal-systems) (7)
- [Meta-Directories & Jumping-Off Points](#meta-directories--jumping-off-points)
- [Contributing](#contributing)
- [License](#license)

## Radio & Optical Astronomy

Robotic and remotely steerable optical and radio telescopes supporting discoveries in variable stars, exoplanet transits, near-Earth asteroids, supernovae, pulsars, and galactic structure.

| Instrument | Hardware & Capability | Tier | Interface / API | What You Can Discover / Run |
| :--- | :--- | :---: | :--- | :--- |
| [**SALSA (Onsala Space Observatory)**](https://salsa.oso.chalmers.se/) | 2.3 m parabolic radio telescopes (21 cm / 1420 MHz H I line) | **A** | Web UI (live control & booking) | Map Milky Way spiral arms and rotation curve, detect neutral hydrogen clouds, observe solar radio emission, track GNSS satellites |
| [**PICTOR**](https://pictortelescope.com/) | 1.5 m open-source parabolic radio telescope (21 cm / 1420 MHz) | **A** | Web UI (drift-scan submission) | Free public drift-scan radio observations of neutral hydrogen and galactic continuum sources |
| [**MicroObservatory (CfA / NASA)**](https://mo-www.cfa.harvard.edu/MicroObservatory/) | Automated ground-based optical robotic telescope network | **A** | Web UI (queue + FITS download) | Photometry of exoplanet transits, variable stars, comets, and deep-sky objects using raw FITS files |
| [**Burke-Gaffney Observatory**](https://www.ap.smu.ca/bgo/) | 0.61 m (24-inch) PlaneWave CDK24 robotic optical telescope | **A** | Web / Messaging bots (FITS output) `API` | Targeted optical photometry and astrometry of variable stars, minor planets, and transients |
| [**Skynet & Green Bank 20 m Radio Telescope**](https://skynet.unc.edu/) | Global robotic optical telescope network + 20 m Green Bank radio dish | **B** | Web UI & Queue API `API` | Supernova/GRB follow-up, asteroid tracking, radio spectroscopy, and pulsar timing (free via Skynet University or academic partnerships) |
| [**GAVRT (Goldstone Apple Valley Radio Telescope)**](https://www.lewiscenter.org/gavrt/) | 34 m NASA Deep Space Network radio antenna | **B** | Live remote control (trained teams) | Quasar monitoring, planetary radio emissions, solar mapping, and spacecraft tracking for trained educator/citizen-science groups |
| [**Dwingeloo Radio Telescope (CAMRAS)**](https://www.camras.nl/) | 25 m historic steerable radio telescope | **B** | Scheduled remote campaigns / WebSDR | Pulsar timing, 21 cm hydrogen-line mapping, and Earth-Moon-Earth (EME) radio experiments via open proposals |
| [**Las Cumbres Observatory (LCO) & Faulkes Telescopes**](https://lco.global/) | 24/7 global robotic network of 0.4 m, 1 m, and 2 m optical telescopes | **B / C** | Web UI & REST API `API` | Continuous time-domain astronomy: exoplanet follow-up, microlensing, supernovae, NEOs (free via Global Sky Partners or Open Access proposals) |
| [**Liverpool Telescope & The Schools' Observatory**](https://telescope.livjm.ac.uk/) | 2.0 m fully robotic optical telescope | **B / C** | Web portal & robotic queue `API` | Rapid-response transient follow-up (GRBs, novae, supernovae) and spectroscopy; free for schools via NSO and researchers via proposals |
| [**Open University Telescopes (PIRATE & COAST)**](https://www.telescope.org/) | Robotic optical telescopes operated by The Open University | **B** | Web UI (via OpenLearn course) | Optical photometry and variable-star observations (free via OpenLearn enrollment) |
| [**The Virtual Telescope Project**](https://www.virtualtelescope.eu/) | Robotic optical telescopes at Bellatrix Observatory | **B** | Web UI / Real-time sessions | Real-time tracking of near-Earth asteroids, comets, and bright astronomical transients |
| [**Flagship Open-Proposal Observatories (JWST, HST, Chandra, TESS, VLA, ALMA)**](https://www.stsci.edu/) | Premier space and ground observatories across radio, IR, optical, and X-ray bands | **C** | Queue / Service-mode observing `API` | Frontier astrophysics across all wavelengths; 100% free worldwide via dual-anonymous peer-reviewed proposals (open to independent researchers) |

## Quantum Computing & Quantum Hardware (Real QPUs)

Cloud-accessible physical quantum processing units (superconducting, photonic, and annealing) for quantum error mitigation, Hamiltonian simulation, and quantum algorithms.

| Instrument | Hardware & Capability | Tier | Interface / API | What You Can Discover / Run |
| :--- | :--- | :---: | :--- | :--- |
| [**IBM Quantum Platform (Open Plan)**](https://quantum.ibm.com/) | Superconducting transmon QPUs (e.g., 100+ qubit IBM Heron processors) | **A** | Python (Qiskit Runtime) & REST API `API` | Up to 10 min of real QPU runtime every 28 days for quantum error mitigation, condensed-matter simulation, and novel circuits |
| [**Quantum Inspire (QuTech / TU Delft)**](https://www.quantum-inspire.com/) | Superconducting transmon QPUs (e.g., Tuna-5, Tuna-9, Tuna-17) | **A** | cQASM, Qiskit, PennyLane & Web UI `API` | Free cloud execution on European academic quantum hardware for benchmarking, tomography, and algorithm testing |
| [**D-Wave Leap**](https://cloud.dwavesys.com/) | Quantum annealing processors (Advantage / Advantage2 systems, 5,000+ qubits) | **B** | Python (Ocean SDK) & REST API `API` | Free 3-month trial QPU access via Quantum LaunchPad application (~2-week review; no instant free API token) for Ising spin-glass physics, phase transitions, and sampling |
| [**Quandela Cloud**](https://cloud.quandela.com/) | Integrated photonic quantum processors | **A / B** | Python (Perceval SDK) & Web Hub `API` | Freemium cloud access for linear-optical interference, boson sampling, and photonic quantum algorithms |
| [**Origin Quantum Cloud**](https://qcloud.originqc.com.cn/) | Superconducting QPUs (e.g., Origin Wukong 72-qubit series) | **A / B** | Python (QPanda SDK) & Web UI `API` | Free trial/educational quotas on superconducting gate-based hardware |
| [**Xanadu Quantum Cloud**](https://www.xanadu.ai/cloud/) | Continuous-variable photonic quantum hardware | **B** | Python (Strawberry Fields / PennyLane) `API` | Research/academic access for Gaussian boson sampling and continuous-variable quantum optics |

## Plasma Physics, Fusion, Nuclear, Particle & High-Power Lasers

Physical plasma chambers, tokamaks, research reactors, accelerator beamlines, ultra-high-field magnets, and petawatt laser facilities.

| Instrument | Hardware & Capability | Tier | Interface / API | What You Can Discover / Run |
| :--- | :--- | :---: | :--- | :--- |
| [**GOLEM Tokamak (CTU Prague)**](http://golem.fjfi.cvut.cz/) | Real toroidal magnetic-confinement fusion tokamak | **A / B** | Web UI & HTTP/Script control `API` | Configure magnetic field, gas pressure, and capacitor voltages and fire real tokamak plasma discharges; download full diagnostic waveforms |
| [**PPPL Remote Glow Discharge Experiment (RGDX)**](https://www.pppl.gov/) | Vacuum-tube magnetized plasma apparatus (10,000 C plasma) | **A / B** | Web UI (live controls + webcam) | Control gas pressure, electrode voltage, and magnetic field to study Paschen breakdown, plasma confinement, and instabilities |
| [**IAEA Internet Reactor Laboratory (IRL)**](https://www.iaea.org/) | Live university and national nuclear research reactors | **B** | Live telemetry + operator-mediated control | Control-rod worth, neutron flux kinetics, and reactor physics experiments for partner university nuclear engineering programs |
| [**CERN Beamline for Schools (BL4S)**](https://beamlineforschools.cern/) | Real proton/secondary particle accelerator beamline at CERN / DESY | **B / C** | Full experiment execution (annual competition) | Original particle-physics detector and beamline experiments designed and run by winning high-school teams at zero cost |
| [**LaserNetUS**](https://www.lasernetus.org/) | High-intensity, petawatt-class laser facilities (DOE FES) | **C** | Peer-reviewed user proposals | High-energy-density physics, laser-plasma particle acceleration, and laboratory astrophysics |
| [**ELI (Extreme Light Infrastructure)**](https://eli-laser.eu/) | Multi-petawatt & attosecond laser user facilities | **C** | Peer-reviewed user calls | Attosecond electron dynamics, nuclear photonics, and extreme-field QED |
| [**National High Magnetic Field Laboratory (MagLab)**](https://nationalmaglab.org/) | World's highest-field continuous (45 T) & pulsed (100 T) magnets + ultra-high-field NMR | **C** | Peer-reviewed proposals (remote NMR/magnet ops) | Unconventional superconductivity, quantum materials, and high-field solid-state/solution NMR |

## Synchrotrons, Neutron Sources & Materials / Chemistry

National and international light sources, neutron scattering reactors/spallation sources, X-ray diffractometers, and nanoscale characterization centers offering free non-proprietary remote or mail-in access.

| Instrument | Hardware & Capability | Tier | Interface / API | What You Can Discover / Run |
| :--- | :--- | :---: | :--- | :--- |
| [**UNESCO UNESRALE**](https://www.unesco.org/) | Remote-controlled single-crystal X-ray diffractometers (XRD) | **B** | Mail-in crystals + remote instrument control | Solve novel crystal structures via remote XRD operation (open calls prioritizing under-resourced researchers) |
| [**U.S. DOE Synchrotron Light Sources (APS, ALS, NSLS-II, SSRL)**](https://www.aps.anl.gov/) | Ultra-bright X-ray beamlines (XRD, XAS, SAXS, MX, tomography) | **C** | Mail-in + live remote beamline GUI / Bluesky `API` | New protein crystal structures, operando battery/catalysis chemistry, and high-pressure materials discovery |
| [**European Synchrotrons (ESRF, Diamond Light Source, SOLEIL)**](https://www.esrf.fr/) | High-energy X-ray beamlines with automated robotic sample changers | **C** | Mail-in + remote MxCuBE web/GUI control `API` | Macromolecular crystallography, X-ray tomography, and condensed-matter spectroscopy (100% free for open-access research) |
| [**Neutron Scattering Facilities (ORNL HFIR & SNS; ILL Grenoble)**](https://neutrons.ornl.gov/) | High-flux reactor and spallation neutron scattering beamlines | **C** | Mail-in diffraction & remote experiment monitoring | Quantum magnetism, hydrogen storage, battery electrolytes, polymers, and biological membrane structure |
| [**EMSL (Environmental Molecular Sciences Lab, PNNL)**](https://www.emsl.pnnl.gov/) | High-field NMR, FT-ICR mass spectrometry, cryo-EM, multi-omics | **C** | Open user proposals (remote/mail-in workflows) | Atmospheric chemistry, biogeochemistry, catalysis, and molecular biology |
| [**DOE Nanoscale Science Research Centers (Molecular Foundry, CNMS, CNM, CFN, CINT)**](https://nsrcportal.sandia.gov/) | Aberration-corrected TEM/STEM, nanofabrication, scanning probe & spectroscopy suites | **C** | Peer-reviewed proposals (remote characterization + staff) | Atomic-resolution imaging of 2D materials, quantum dots, catalysts, and nanodevices |

## Biology, Structural Biology, Microscopy & Wetware Neuroscience

Remote-operated electron microscopes, national cryo-EM fleets, cloud-connected organoid electrophysiology, and living wetware platforms.

| Instrument | Hardware & Capability | Tier | Interface / API | What You Can Discover / Run |
| :--- | :--- | :---: | :--- | :--- |
| [**Bugscope (UIUC Beckman Institute)**](https://bugscope.beckman.illinois.edu/) | Environmental Scanning Electron Microscope (ESEM) | **B** | Mail-in specimens + live browser ESEM control | Microscale morphology of insects, biomaterials, and environmental samples (free for K-12 and educational groups) |
| [**FinalSpark Neuroplatform**](https://finalspark.com/) | Living human brain organoids on multi-electrode arrays (MEAs) | **B** | 24/7 Python API & Web interface `API` | Closed-loop electrical stimulation and recording on live neural organoids for wetware computing and plasticity research (free academic grants) |
| [**WetAI / Braingeneers (UCSC & UCSF)**](https://braingeneers.gi.ucsc.edu/) | IoT-connected cerebral organoid electrophysiology (Piphys), microfluidics (Autoculture), and microscopy (Picroscope) | **B** | Cloud IoT / Python notebooks `API` | Remote organoid neural recording, automated culture perturbations, and collaborative neurobiology experiments |
| [**NIH National Cryo-EM Centers (NCCAT, PNCC, S2C2)**](https://www.cryoemcenters.org/) | Fleet of 300 kV Titan Krios cryo-electron microscopes with direct electron detectors | **C** | Ship-and-shoot grids + live remote data collection | Atomic-resolution 3D structures of proteins, viruses, and macromolecular complexes via single-particle cryo-EM and cryo-ET |
| [**National Cryo-Electron Microscopy Facility (NCEF / NCI)**](https://frederick.cancer.gov/) | Titan Krios cryo-EM microscopes | **C** | Mail-in grids + remote monitoring | High-resolution structural biology supporting cancer research (free for qualifying academic/non-profit users) |

## Neuromorphic Computing & Brain-Inspired Hardware

Physical analog and digital spiking-neuron hardware systems accessible via cloud queues.

| Instrument | Hardware & Capability | Tier | Interface / API | What You Can Discover / Run |
| :--- | :--- | :---: | :--- | :--- |
| [**EBRAINS — BrainScaleS-2**](https://www.ebrains.eu/) | Analog/mixed-signal neuromorphic silicon wafers running 1,000-10,000x biological real time | **A / B** | Python (PyNN / PyTorch) & Jupyter `API` | Accelerated synaptic plasticity, dendritic computation, and ultra-low-energy analog neural networks |
| [**EBRAINS — SpiNNaker**](https://www.ebrains.eu/) | Massively parallel custom ARM-based spiking neural network machine | **A / B** | Python (PyNN / sPyNNaker) & Job Manager `API` | Real-time large-scale spiking neural networks and computational neuroscience simulations on physical hardware |

## Space, Orbital Testbeds & Ionospheric Science

In-orbit flying software/hardware laboratories, global satellite ground-station networks, GPS-disciplined HF/VHF radio receivers, and active ionospheric research transmitters.

| Instrument | Hardware & Capability | Tier | Interface / API | What You Can Discover / Run |
| :--- | :--- | :---: | :--- | :--- |
| [**SatNOGS Global Network**](https://network.satnogs.org/) | Crowd-sourced automated VHF/UHF/L-band satellite ground-station antennas | **A** | Web UI & REST API `API` | Schedule live RF observations of LEO/MEO satellites over any ground station worldwide; download raw waterfall/audio/telemetry |
| [**KiwiSDR & WebSDR Global Networks**](http://rx.kiwisdr.com/) | GPS-disciplined, browser-tunable HF/VHF software-defined radio receivers (10 kHz-30 MHz) | **A** | Web UI & Python client (kiwiclient) `API` | Used in HamSCI research to measure solar-flare SIDs, eclipse ionospheric drops, atmospheric gravity waves (Doppler), and TDoA geolocation |
| [**ESA OPS-SAT Space Lab (OPS-SAT VOLT)**](https://www.esa.int/) | Open-access flying laboratory nanosatellite program (OPS-SAT-1 re-entered May 2024; successor OPS-SAT VOLT targeting 2027 with reconfigurable flight computer, SDR, and optical payload) | **B** | In-orbit software/experiment upload `API` | Execute novel onboard AI, SDR, optical communications, and autonomous mission-control experiments directly in orbit (open-access archive from OPS-SAT-1; upcoming flight opportunities on OPS-SAT VOLT) |
| [**European Astro Pi Challenge**](https://astro-pi.org/) | Two space-hardened Raspberry Pi units with cameras and environmental sensors aboard the ISS | **B** | Python code submission (youth up to age 19) `API` | Measure ISS orbital speed, Earth albedo/NDVI imagery, and spacecraft micro-environment from ~400 km altitude |
| [**HAARP (Univ. of Alaska Fairbanks)**](https://haarp.gi.alaska.edu/) | High-power HF phased-array ionospheric transmitter + magnetometers, riometers, and radars | **C** | Open research campaign proposals | Active ionospheric plasma physics, artificial airglow, ELF/VLF wave generation, and space-weather propagation |

## Robotics & Cyber-Physical Systems

Physical multi-robot swarms, programmable UAVs, and autonomous ground rover testbeds.

| Instrument | Hardware & Capability | Tier | Interface / API | What You Can Discover / Run |
| :--- | :--- | :---: | :--- | :--- |
| [**The Robotarium (Georgia Tech)**](https://www.robotarium.gatech.edu/) | Physical multi-robot / swarm robotics testbed with overhead motion capture and barrier-certificate safety | **A** | Python / MATLAB submission via Web UI `API` | Validate decentralized swarm control, multi-agent coordination, and resilient robotics algorithms on real robots with trajectory data & video |
| [**AERPAW (NC State / NSF PAWR)**](https://aerpaw.org/) | Programmable UAVs (drones), autonomous ground rovers, and fixed 5G/SDR towers | **B** | Remote batch script submission (Python/SDR) `API` | Flying 5G base stations, aerial wireless propagation, UAV swarm networking, and spectrum sharing on live drones |

## Wireless, RF, IoT, Networking & Bare-Metal Systems

City-scale software-defined radio testbeds, dense IoT sensor arrays, hardware RF emulators, programmable wide-area networks, and power-metered bare-metal HPC clusters.

| Instrument | Hardware & Capability | Tier | Interface / API | What You Can Discover / Run |
| :--- | :--- | :---: | :--- | :--- |
| [**FIT IoT-LAB**](https://www.iot-lab.info/) | 1,500+ physical low-power IoT/wireless nodes (ARM Cortex-M, LoRa, BLE, 802.15.4) with live power & RF monitoring | **A** | Web UI, CLI, REST API & Jupyter `API` | Flash custom firmware to real sensor fleets and measure physical energy consumption, mesh routing, and RF interference |
| [**POWDER (Univ. of Utah / NSF PAWR)**](https://powderwireless.net/) | City-scale SDRs, 5G/6G, Open RAN, massive MIMO, and mobile shuttle-mounted radios | **B** | Web portal, Python profiles & SSH `API` | Dynamic spectrum sharing, Open RAN control, massive MIMO, and vehicular wireless propagation |
| [**COSMOS (Columbia / CCNY / NSF PAWR)**](https://www.cosmos-lab.org/) | Dense urban millimeter-wave (mmWave), optical-wireless, and edge-cloud testbed | **B** | Web portal & SSH `API` | Ultra-low-latency urban mmWave, optical switching, and smart-city edge-cloud convergence |
| [**Colosseum (Northeastern University)**](https://colosseum-net.org/) | World's largest hardware RF channel emulator (256 USRP SDRs + massive FPGA fabric) | **B** | Remote container & SSH execution `API` | Reproducible hardware-in-the-loop AI/ML spectrum sharing and O-RAN experiments across complex RF environments |
| [**FABRIC (NSF)**](https://fabric-testbed.net/) | Programmable 100 Gbps+ wide-area optical network with SmartNICs, FPGAs, GPUs, and P4 switches | **B** | Python (FABlib), Jupyter & SSH `API` | Next-generation internet architecture, P4 programmable networking, distributed ML, and wide-area cybersecurity |
| [**Chameleon Cloud & CloudLab (NSF)**](https://www.chameleoncloud.org/) | Large-scale bare-metal reconfigurable compute, GPU, FPGA, storage, and SDN clusters | **B** | OpenStack / Emulab profiles, Python & SSH `API` | Full root bare-metal experimentation for OS design, computer architecture, distributed systems, and security |
| [**Grid'5000 (Inria)**](https://www.grid5000.fr/) | Multi-site bare-metal HPC/distributed-systems testbed with per-node hardware wattmeters | **B** | CLI, REST API, Python (EnOSlib) & SSH `API` | Reproducible HPC, custom Linux kernel experiments, and hardware-measured energy-efficiency ('green computing') research |

## Meta-Directories & Jumping-Off Points

- [**U.S. DOE Office of Science User Facilities**](https://science.osti.gov/User-Facilities) — Central index of 28 national light sources, neutron sources, nanoscale centers, accelerators, and environmental facilities (free for non-proprietary peer-reviewed research).
- [**NSF PAWR (Platforms for Advanced Wireless Research)**](https://advancedwireless.org/) — Hub for POWDER, COSMOS, AERPAW, and ARA (rural broadband/agriculture wireless testbed).
- [**NIH Common Fund Cryo-EM Centers**](https://www.cryoemcenters.org/) — Unified portal for NCCAT, PNCC, S2C2, and national cryo-ET centers.
- [**HamSCI (Ham Radio Science Citizen Investigation)**](https://hamsci.org/) — Coordinates peer-reviewed ionospheric and space-weather experiments using global remote SDR networks.
- [**Awesome Open Science (GitHub)**](https://github.com/awelist/awesome-open-science) — Broad open-science tools, platforms, and reproducible research ecosystem.
- [**GitHub instrument-control Topic**](https://github.com/topics/instrument-control) — Open-source software frameworks (PyMeasure, Hololinked, INDI, lab-instrument-mcps) for remotely automating lab equipment.

## Contributing

Know a real physical scientific instrument, observatory, beamline, wet lab, or hardware testbed that offers free remote access? Contributions are very welcome! Please read [`CONTRIBUTING.md`](CONTRIBUTING.md), add your entry to [`instruments.json`](instruments.json), and run `python3 scripts/generate_readme.py`.

## License

[![CC0](https://licensebuttons.net/p/zero/1.0/88x31.png)](https://creativecommons.org/publicdomain/zero/1.0/)

To the extent possible under law, the contributors have waived all copyright and related or neighboring rights to this work under [CC0 1.0 Universal](LICENSE).
