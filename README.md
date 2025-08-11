<!-- # leatherback.example.interactive -->
[![Python](https://img.shields.io/badge/python-3.11-blue.svg)](https://docs.python.org/3/whatsnew/3.11.html)
![Static Badge](https://img.shields.io/badge/License-Apache_2.0-blue.svg)
[![Static Badge](https://img.shields.io/badge/Ubuntu-22.04-green)](https://releases.ubuntu.com/22.04/)

<!-- PROJECT LOGO -->
<br />
<div align="center">
  <a href="https://github.com/othneildrew/Best-README-Template">
    <img src="data/goatracer02.png" alt="Logo" >
  </a>

  <h3 align="center">Leatherback Example Interactive</h3>

  <p align="center">
    An awesome template to jumpstart your IsaacSim projects !
    <br />
    <a href="https://github.com/othneildrew/Best-README-Template"><strong>Explore the docs »</strong></a>
    <br />
    <br />
    <a href="https://github.com/othneildrew/Best-README-Template">View Demo</a>
    &middot;
    <a href="https://github.com/othneildrew/Best-README-Template/issues/new?labels=bug&template=bug-report---.md">Report Bug</a>
    &middot;
    <a href="https://github.com/othneildrew/Best-README-Template/issues/new?labels=enhancement&template=feature-request---.md">Request Feature</a>
  </p>
  
</div>
<!-- TODO: Add the youtube link for the Demoa nd setup the Issues page -->
<!-- TODO: Add a github page for the docs -->

# Intro

This Omniverse Extension works as an example that shows how to run a policy in IsaacSim for a F1Tenth car based on the project Leatherback. The policy is trained on IsaacLab and further deployed on IsaacSim.



## ROADMAP 

- [x] Initial project setup
- [ ] ZMQ support to test on real hardware
- [ ] Support for JIT
- [ ] button to import policy ONNX/JIT
- [ ] Add Additional Templates w/ Examples
- [ ] Isometric view for the intro
- [ ] Add a dynamic way to control the waypoints

## Dependencies

This extension depends on a special extension that requires to me manually installed similar to IsaacLab.

## Installation

**Step 1** - Go to the isaacsim root installation, (a.k.a where the python.sh is)

**Step 2**- Add the extension path to the ```setup_python_env.sh```

At the very end of the script for the following line 

```bash
export PYTHONPATH=$PYTHONPATH ................ 
```

add the path to your awesome extension, as example:

```bash
:/home/user/Documents/GitHub/renanmb/leatherback-extensions/leatherback.policy.example
```

This is important so the extension manager can locate the extension.

**Step 3** - Install the dependencies

IsaacSim has its own python binaries so you must install dependencies like onnxruntime and onnx.

```bash
~/isaacsim ./python.sh -m pip install onnxruntime onnx
```

This requires further work and automation, IsaacLab has a great example on this.


> [!NOTE]  
> - This Project was done in IsaacSim 4.5 with Ubuntu 22.04, Nvidia Drivers 570.169 and CUDA version 12.8
> - The extension that runs inference requires custom install

> [!TIP]
> Optional information to help a user be more successful.

> [!IMPORTANT]  
> Crucial information necessary for users to succeed.

> [!WARNING]  
> Critical content demanding immediate user attention due to potential risks.

> [!CAUTION]
> Negative potential consequences of an action.