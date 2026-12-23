# Video Game Sales - Hadoop Streaming (COMP 20045, CW3)

Student: Mohammed Ibrahim Al-Maimani

ID: 19f19358

Total global sales of the Action genre, calculated with Hadoop Streaming (Python mapper and reducer) on a Cloudera QuickStart VM, with the input stored in HDFS.

## Files

mapper_full.py: mapper for the real vgsales.csv (comma-separated, uses the Python csv module, Genre = column 5, Global_Sales = column 11)

reducer.py: reducer, sums the Global_Sales values of the Action games

vgsales500.csv: the first 500 records of vgsales.csv plus the header (501 lines), used as the cluster input

vgsales.csv: full dataset (16,598 records)

mapper.py and vgsales1.csv: first version, 20-record tab-separated sample

README_STEPS.txt: commands

## Run (500-record sample)

hadoop jar /usr/lib/hadoop-mapreduce/hadoop-streaming.jar -files mapper_full.py,reducer.py -mapper "python mapper_full.py" -reducer "python reducer.py" -input /user/cloudera/vgsales_input/vgsales500.csv -output /user/cloudera/vgsales_output

## Results

500-record sample: Action = 563.00 million units (106 Action records, job_1797995586256_0002, map input records 501)

20-record sample (first version): Action = 18.36 (job_1796794787319_0007)

Full dataset check: Action = 1,751.18 million units (3,316 Action games)
