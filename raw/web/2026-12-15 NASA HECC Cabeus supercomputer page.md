---
url: https://www.nas.nasa.gov/hecc/resources/cabeus.html
fetched: 2026-12-15
publisher: "NASA Advanced Supercomputing Division, High-End Computing Capability"
published: 2026-11-23
original: 2026-12-15 NASA HECC Cabeus supercomputer page.html
rehost: yes
---

_Markdown copy of 2026-12-15 NASA HECC Cabeus supercomputer page.html, made 2026-12-15. The original is the authority._
* [To Content](#Main)
* [To Navigation](#TopNav)
* [To Footer](#Footer)

[![NASA logo](/hecc/assets/images/template/nasa_meatball_header.png)](https://www.nasa.gov)

[NASA Home](https://www.nasa.gov) | [HEC Program](http://www.hec.nasa.gov) | [NAS Division](https://www.nas.nasa.gov)

* [Home](/hecc/)
* [About HECC](#url)
  + [HECC Portfolio](/hecc/about/hecc_portfolio.html)
  + [User Success](/hecc/about/hecc_user_success.html)
  + [HECC Historic Utilization](/hecc/about/hecc_historic.html)
  + [HECC Reports](/hecc/about/hecc_reports.html)
  + [Management Contact](/hecc/about/hecc_contact.html)
* [Resources](#url)
  + [Computing Environment](/hecc/resources/environment.html)
  + [Aitken](/hecc/resources/aitken.html)
  + [Athena](/hecc/resources/athena.html)
  + [Cabeus](/hecc/resources/cabeus.html)
  + [Electra](/hecc/resources/electra.html)
  + [Endeavour](/hecc/resources/endeavour.html)
  + [Data Storage](/hecc/resources/storage_systems.html)
  + [Networks](/hecc/resources/networks.html)
  + [hyperwall](/hecc/resources/viz_systems.html)
  + [Legacy Systems](/hecc/resources/legacy.html)
* [Services](#url)
  + [Services Overview](/hecc/services/hecc_services.html)
  + [Systems Services](/hecc/services/supercomputing_systems_service.html)
  + [Application Optimization](/hecc/services/application_optimization.html)
  + [End-to-End Networking](/hecc/services/networking_service.html)
  + [Visualization & Data Analysis](/hecc/services/visualization_service.html)
  + [Custom Storage & Support](/hecc/services/storage_service.html)
  + [Data Science](/hecc/services/data_analytics_service.html)
  + [Data Publication & Discovery](/hecc/services/data_publication_service.html)
  + [Science Pipeline](/hecc/services/science_data_pipeline.html)
* [Data Portal](#url)
  + [Overview](/hecc/services/dataportal.html)
  + [Share Data](/hecc/services/sharedata.html)
  + [Data Catalog](https://data.nas.nasa.gov/)
* [Accounts](#url)
  + [Eligibility](/hecc/accounts/eligibility.html)
  + [Account Process Overview](/hecc/accounts/process.html)
  + [Request Allocations](/hecc/accounts/allocations.html)
  + [Get Accounts](/hecc/accounts/getaccounts.html)
* [Support](#url)
  + [User Support](/hecc/support/user_support.html)
  + [Announcements](/hecc/support/kb/news/)
  + [User Outreach](/hecc/support/user_outreach.html)
  + [System Status](/hecc/support/system_status.html)
  + [FAQ](/hecc/support/kb/160/)
  + [New User Orientation](/hecc/support/kb/161/)
  + [Knowledge Base](/hecc/support/kb/)
  + [Training](/hecc/support/training.html)
  + [Policies](/hecc/support/kb/157/)
  + [Downloads](/hecc/support/kb/files/)

# [High-End Computing Capability](/hecc/ "HECC home page")

Computing power to answer NASA's complex science and engineering questions

# Cabeus Supercomputer

![Cabeus supercomputer at the NASA Advanced Supercomputing facility](/hecc/assets/images/content/Cabeus_2024_Aisle_small.jpg)

Cabeus is NASA's latest GPU system, currently comprised of 128 NVIDIA GPU A100 nodes and 804 NVIDIA GH200 superchip nodes. The statistical information on this page is split into two groups based on their operating system: the A100 augmented nodes using x86\_64 and the GH200 nodes using aarch64.

Named after a lunar crater in the south polar region of the Moon, Cabeus is a cluster system built to support high performance computing and machine learning/artificial intelligence applications that can benefit from GPU technology.

## System Architecture

### A100 Nodes

* Manufacturer: HPE
* 12 racks (128 nodes)
* 5.31 Pflop/s peak cluster
  * Total CPU cores: 8,192
  * Total GPU cores: 1,769,472
  * Total memory: 106 TB
    + CPU host memory: 65 TB
    + GPU memory: 40 TB

### GH200 Nodes

* Manufacturer: Supermicro
* 34 racks (804 nodes)
* 30.1 Pflop/s peak cluster
  * Total CPU cores: 57,888
  * Total GPU cores: 6,792,192
  * Total memory: 463.1 TB
    + CPU host memory: 385.9 TB
    + GPU memory: 77.2 TB

Cabeus Node Detail

|  | Grace Hopper-GH200 Nodes | Milan-A100 Nodes |
| --- | --- | --- |
| Number of Nodes | 804 | 128 |
| Processors per Node | One superchip containing a 72-core CPU and GPU pair | One 64-core host processor and four GPU coprocessors |
| Node Types | NVIDIA Grace Neoverse V2 (CPU); NVIDIA Hopper H100 (GPU) | AMD 7763 EPYC (host); NVIDIA Ampere A100 (GPU) |
| Processor Speed | 3.47 GHz (host); 1,980 MHz (GPU) | 2.45 GHz (host); 1,275 MHz (GPU) |
| L3 Cache | 114 MB shared by 72 cores per CPU processor | 32 MB shared by 8 cores in a Core Complex (CCX), total of 256 MB per processor |
| Memory Type | LPDDR5X (host); HBM3 (GPU) | DDR4 FB-DIMMs (host); HBM2e (GPU) |
| Memory Size | 480 GB (host); 96 GB (GPU) | 512 GB per node (host); 80 GB per GPU card |
| Interconnects | InfiniBand NDR host channel adapter and switches (host) | InfiniBand HDR host channel adapter and switches (host) |

## Operating Environment

* Operating System: Tri-Lab Operating System Stack (TOSS)
* Job scheduler: Altair PBS Professional
* Compilers: Intel, NVIDIA HPC, and GNU C, C++ and Fortran
* MPI: HPE MPT, NVIDIA HPC OpenMPI

## Quick Links

* [News](/hecc/support/kb/news/)
* [User Documentation](/hecc/support/kb/)
* [myNAS User Portal](https://portal.nas.nasa.gov)
* [System Status](/hecc/support/system_status.html)
* [FAQ](/hecc/support/kb/160/)
* [Get Accounts](/hecc/accounts/getaccounts.html)
* [New User Orientation](/hecc/support/kb/161/)
* [Training Webinars](/hecc/support/training.html)

**Can't find what you're looking for?** NAS User Support is available 24x7x365:
(800) 331-8737
(650) 604-4444
support@nas.nasa.gov

## Now at HECC

Select a Machine Status Panel

HECC Systems Overview
Athena CPUs
Athena Jobs
Aitken CPUs
Aitken Jobs
Electra CPUs
Electra Jobs
Cabeus GPUs
Cabeus Jobs
Endeavour CPUs

Storage Filesystems

Your browser does not support inline frames or is currently configured not to display inline frames. Content can be viewed at actual page: <a href="/monitoring/microhud/mhud\_cpus.html?system=electra">https://www.nas.nasa.gov/monitoring/microhud/mhud\_cpus.html?system=cabeus</a>

Live status information for Athena, Aitken, Electra, Cabeus and Endeavour can only be viewed with Javascript enabled in your browser.

* [Contact Us](#contactpop)
* Contact Us
* [Site Feedback](#feedbackpop)
* Site Feedback
* [Site Map](/hecc/sitemap.html)

### Contact Us

#### General User Assistance

* 24x7x365 Help Desk
* **Toll-free**: (800) 331-8737
* **Local**: (650) 604-4444
* **E-mail**: support@nas.nasa.gov

#### Security

* Report security issues 24x7x365
* **Toll-free**: 1-877-NASA-SEC (1-877-627-2732)
* **E-mail**: soc@nasa.gov

#### User Documentation

* Michelle Moyer, Technical Content Lead
* Katie Pitta, Technical Writer

#### High-End Computing Capability (HECC) Portfolio Office

* Haoqiang (Henry) Jin, Deputy Component Manager

#### NASA High-End Computing Program

* For general inquiries:
* **Email**: support@hec.nasa.gov

### Tell Us About It

Our goal is furnish all the information you need to efficiently and effectively use the HECC resources needed for your NASA computational projects.

We welcome your input on features and topics that you would like to see included on this website.

Please send us email with your wish list and other feedback.

![](/hecc/assets/images/template/noscript.png)

* [Home](/hecc/)
* [About](/hecc/about/)
* [Resources](/hecc/resources/)
* [Services](/hecc/services/)
* [Data Portal](/hecc/services/dataportal.html)
* [Accounts](/hecc/accounts/)
* [Support](/hecc/support/)

[![NASA logo](/hecc/assets/images/template/nasa_meatball_footer.png)](https://www.nasa.gov/)

* [NAS Division Website](https://www.nas.nasa.gov)
* [NASA Website](https://www.nasa.gov)
* NASA [Privacy](https://www.nasa.gov/privacy/) and [Accessibility](https://www.nasa.gov/accessibility/)
* [Trademark Notices](/hecc/trademark.html)

* Editor: Michelle Moyer
* Webmaster: John Hardman
* NASA Official: Donovan Mathias
* Last Updated: November 23, 2026
