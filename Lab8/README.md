
# Lab Sorting

This code is part of the lab exercises for the Data Structures course at Harokopio
University of Athens, Dept. of Informatics and Telematics.

## Usage

Compile using: 

```bash
mvn compile
```

Create a jar using:

```bash
mvn package
```

Run main using:

```bash
java -cp target/labs-0.0.1-SNAPSHOT.jar org.hua.labs.App
```

Run unit tests using: 

```bash
mvn test
```

Helper scripts to avoid installing maven are provided. For example in a unix environment use
the `mvnw` shell script while on windows use `mvnw.cmd`. 

## Experiments

In order to run the python experiments script you need python3 with matplotlib. You also need
to install some graphical backend for matplotlib.

On a recent Ubuntu system the following works nicely assuming python3 is installed.

```bash
sudo apt-get install python3-tk
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install matplotlib
./experiments.py
```

