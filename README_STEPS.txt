Hadoop Streaming - Video Game Sales - run on Cloudera QuickStart VM
cd; mkdir mohammed_project; cd mohammed_project
nano ../Downloads/vgsales1.csv      (tab-separated, header + 20 rows; copy of streaming/vgsales1.csv)
cp ../Downloads/vgsales1.csv . ; head -10 vgsales1.csv
nano mapper.py ; nano reducer.py    (see files)
chmod +x mapper.py reducer.py
cat vgsales1.csv | python mapper.py | sort | python reducer.py      # Action 18.36
hdfs dfs -mkdir -p /user/cloudera/vgsales_input
hdfs dfs -put vgsales1.csv /user/cloudera/vgsales_input/
hadoop jar /usr/lib/hadoop-mapreduce/hadoop-streaming.jar -files mapper.py,reducer.py -mapper "python mapper.py" -reducer "python reducer.py" -input /user/cloudera/vgsales_input/vgsales1.csv -output /user/cloudera/vgsales_output
hdfs dfs -cat /user/cloudera/vgsales_output/part-00000             # Action 18.36
