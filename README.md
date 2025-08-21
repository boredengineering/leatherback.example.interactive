<!-- # leatherback.example.interactive -->
[![Python](https://img.shields.io/badge/python-3.11-blue.svg)](https://docs.python.org/3/whatsnew/3.11.html)
![Static Badge](https://img.shields.io/badge/License-Apache_2.0-blue.svg)
[![Static Badge](https://img.shields.io/badge/Ubuntu-22.04-green)](https://releases.ubuntu.com/22.04/)
[![IsaacSim](https://img.shields.io/badge/IsaacSim-4.5.0-silver.svg)](https://docs.isaacsim.omniverse.nvidia.com/4.5.0/index.html)

<!-- PROJECT LOGO -->
<br />
<div align="center">
  <a href="https://github.com/boredengineering/leatherback.example.interactive">
    <img src="data/goatracer02.png" alt="Logo" >
  </a>

  <h3 align="center">Leatherback Example Interactive</h3>

  <p align="center">
    An awesome template to jumpstart your IsaacSim projects !
    <br />
    <a href="https://github.com/boredengineering/leatherback.example.interactive"><strong>Coming Soon -- Explore the docs »</strong></a>
    <br />
    <br />
    <a href="https://github.com/boredengineering/leatherback.example.interactive">Coming Soon -- View Demo</a>
    &middot;
    <a href="https://github.com/boredengineering/leatherback.example.interactive/issues">Report an Issue</a>
    &middot;
    <a href="https://github.com/boredengineering/leatherback.example.interactive/discussions">Request Feature</a>
  </p>
  
</div>
<!-- Description: This extension allows you to play a 3rd person videogame with your real robot -->

# Intro

This Omniverse Extension works as an example that shows how to run a policy in IsaacSim for a F1Tenth car based on the project Leatherback. The policy is trained on IsaacLab and further deployed on IsaacSim.

> [!IMPORTANT]  
> This extension depends on a special extension that requires to me manually installed similar to IsaacLab.

## Dependencies

This extension depends on a special extension ```leatherback.example.ackermann``` that requires to me manually installed similar to IsaacLab.

- [leatherback.example.ackermann](https://github.com/boredengineering/leatherback.example.ackermann)
- [IsaacLab](https://github.com/isaac-sim/IsaacLab)
- [IsaacSim](https://github.com/isaac-sim/IsaacSim)

<!-- How to install the extension that runs inference -->
Please go to [leatherback.example.ackermann](https://github.com/boredengineering/leatherback.example.ackermann) and follow the instructions to get the extension running.

## Getting Started

To enable this extension, go to the Extension Manager menu and enable leatherback.example.interactive extension.

Manual installation

Go to the Extension Manager and in the drop down menu select Settings and add the path to the folder where the extension is located.

Example:

```bash
/home/user/Documents/GitHub/boredengineer
```

The extension manager will automatically look for extension with the name leatherback.example.interactive

## Usage

Step 1: Click on the viewport with the left mouse button to select the environment

Step 2: Use the middle mouse button to generate the waypoints

## ROADMAP 

The end goal would be a sample to build Sim2Real and Real2Sim applications that beyond facilitating debugging the policy, also would allow controlling the robot in real time as well rendering the environment given sensor inputs.

- [x] Initial project setup
- [ ] DOCS + material to create your own extension
- [ ] ZMQ support
- [ ] REAL2SIM support
- [ ] Script for building your own policy controller
- [ ] Add testing and debugging for auto-commit
- [ ] Linter for improving project readability
- [ ] Video Tutorial demo the project and how to use it

<!-- PROJECT Meme -->
<br />
<div align="center">
  <a href="https://github.com/boredengineering/leatherback.example.interactive">
    <img src="data/leatherback-extension.png" alt="Logo" width="300">
  </a>

  <h3 align="center">BIG PLANS !!!</h3>
  
</div>

## Acknowledgement

If you find this work useful for your research/project, please be so kind to give a star and citing this work.

```bibtex
@misc{LeatherbackExampleInteractive,
  author       = {Renan Monteiro Barbosa},
  title        = {Leatherback Example Interactive},
  year         = {2025},
  publisher    = {GitHub},
  journal      = {GitHub repository},
  howpublished = {\url{https://github.com/boredengineering/leatherback.example.interactive}},
}
```
