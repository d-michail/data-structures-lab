# Data Structures Labs

Skeleton projects for the lab sessions of the **Data Structures** undergraduate course at the
[Department of Informatics and Telematics](https://dit.hua.gr/en/),
[Harokopio University of Athens](https://www.hua.gr/en/).

## About the course

Data Structures is a compulsory 6 ECTS course taught in the 3rd semester of the
8-semester undergraduate programme
[BSc in Informatics and Telematics](https://dit.hua.gr/index.php/en/programmata-spoudon-2/proptyxiako/mathimata).
In the labs, students build the basic data structures from scratch in Java and test them with JUnit.

## Labs

| Lab | Topic | Package |
|-----|-------|---------|
| [Lab1](Lab1) | Stack, using an array or a linked list | `org.hua.stack` |
| [Lab2](Lab2) | FIFO queue, using a linked list | `org.hua.queue` |
| [Lab3](Lab3) | Binary min heap | `org.hua.heap` |
| [Lab4](Lab4) | Dynamic array (aka Vector) | `org.hua.darray` |
| [Lab5](Lab5) | Binary search tree | `org.hua.bst` |
| [Lab6](Lab6) | Hash table with chaining | `org.hua.hash` |
| [Lab7](Lab7) | Graph, using adjacency lists and an adjacency matrix | `org.hua.graph` |
| [Lab8](Lab8) | Basic sorting algorithms, with Python plotting experiments | `org.hua.labs` |

## Getting started

Each lab is a separate Maven project. You need a JDK. Maven itself is optional, because every lab
has a Maven wrapper (`./mvnw` on Linux/macOS, `mvnw.cmd` on Windows).

```bash
cd Lab1
./mvnw compile    # compile
./mvnw test       # run the unit tests
./mvnw package    # build target/labs-0.0.1-SNAPSHOT.jar
java -cp target/labs-0.0.1-SNAPSHOT.jar org.hua.stack.App
```

Each lab's own README gives its main class and any extra steps.

## About the Department of Informatics and Telematics

The [Department of Informatics and Telematics](https://dit.hua.gr/en/) (DIT) was founded in 2006
and began operating in 2007. It belongs to the School of Digital Technology. Its work focuses on
Computer Science, with emphasis on Artificial Intelligence, the Internet of Things, big data,
machine learning and network-centric applications, along with e-business, e-governance,
digital health and smart cities.

The department offers:

- **Undergraduate:** BSc in Informatics and Telematics (taught in Greek), and an English-taught
  BSc in Information Technology for international students.
- **Postgraduate:** MSc in Advanced Information Systems and Applications, MSc in Applied
  Informatics, MPhil in Computer Science and Informatics.
- **Doctoral:** a PhD programme, and an International Doctoral Programme since 2019.

## About Harokopio University of Athens

[Harokopio University of Athens](https://www.hua.gr/en/) (HUA) is a public Higher Education
Institution founded in 1990 in Athens. Its main campus is at El. Venizelou Ave. 70, 17676 Kallithea, Attica, Greece. The Department of
Informatics and Telematics is housed in the university's building in Tavros.

---

Dept. of Informatics & Telematics · Harokopio University of Athens
