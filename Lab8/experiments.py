#!/usr/bin/env python

# This code is part of the lab exercises for the Data Structures course at Harokopio
# University of Athens, Dept. of Informatics and Telematics.

import sys
import os
import subprocess
import csv
import matplotlib.pyplot as plt

def run_cmd(cmd):
    #print ("Running: %s" % cmd)
    response = subprocess.run(cmd.split(" "), stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    out = response.stdout.decode("utf-8")
    return out

def main(argv):

    root_path = os.path.dirname(os.path.realpath(__file__))

    algs = [ "quicksort", "mergesort", "selectionsort", "insertionsort", "bubblesort" ]
    #algs = [ "quicksort", "mergesort" ]

    plt.xlabel('Problem Size')
    plt.ylabel('Wall Time (sec)')
    plt.title('Sorting Algorithms')

    for alg in algs: 
        x = []
        y = []
        for n in range(250, 5000, 250):
        #for n in range(250000, 1000000, 250000):
            x.append(n)
            avg = 0
            for seed in range(1, 11):
                out = run_cmd('java -cp %s/target/labs-0.0.1-SNAPSHOT.jar org.hua.labs.App %s %d %d' %(root_path, alg, n, seed))
                seconds = out.split()[3]
                avg += float(seconds)
            avg /= 10
            y.append(avg)
            print ('%s, %d, %f' %(alg, n, avg))

        plt.plot(x, y, label=alg)    

    plt.legend()
    plt.show()
    # plt.savefig('comparison.png')

    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv))

