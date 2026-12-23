# Video Game Sales - Hadoop Streaming (COMP 20045, CW3)

Student: Mohammed Ibrahim Al-Maimani

ID: 19f19358

Total global sales of the Action genre, calculated with Hadoop Streaming (Python mapper and reducer) on a Cloudera QuickStart VM, with the input stored in HDFS. The job runs on the complete dataset (all records).

## Files

mapper_full.py: mapper for the real vgsales.csv (comma-separated, uses the Python csv module, Genre = column 5, Global_Sales = column 11)

reducer.py: reducer, sums the Global_Sales values of the Action games

vgsales.csv: the complete dataset (16,598 records plus the header, 1,355,781 bytes), used as the cluster input

vgsales500.csv: the first 500 records plus the header (501 lines), used for an earlier test run

mapper.py and vgsales1.csv: first version, 20-record tab-separated sample

README_STEPS.txt: commands

## Moving the file into the VM

The file was moved from Windows into the Cloudera VM with a VirtualBox shared folder (Devices > Shared Folders > Shared Folders Settings, folder name mohammed_shared, Auto-mount, Make Machine-permanent). Because the folder did not mount automatically, it was mounted by hand:

sudo mkdir -p /mnt/shared

sudo mount -t vboxsf mohammed_shared /mnt/shared

sudo cp /mnt/shared/vgsales.csv .

Then the file was uploaded to HDFS:

hdfs dfs -mkdir -p /user/cloudera/vgsales_input

hdfs dfs -put vgsales.csv /user/cloudera/vgsales_input/

## Run (complete dataset)

hadoop jar /usr/lib/hadoop-mapreduce/hadoop-streaming.jar -files mapper_full.py,reducer.py -mapper "python mapper_full.py" -reducer "python reducer.py" -input /user/cloudera/vgsales_input/vgsales.csv -output /user/cloudera/vgsales_output

## Results

Complete dataset: Action = 1751.18 million units (3,316 Action records, job_1797995586256_0003, map input records 16,599, map output records 3,316, reduce output records 1)

500-record test run: Action = 563.00 million units (106 Action records, job_1797995586256_0002)

20-record sample (first version): Action = 18.36 (job_1796794787319_0007)
