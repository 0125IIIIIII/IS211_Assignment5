Run the script:

For one server just run simulation.py;
For multiple servers run with argument, for instance simulation.py 3 or simulation.py 2.

Results:

After running simulations for 1, 2 and 3 servers; 
For 1 server there is higher average latency due to sequential processing and queue buildup.Sample 1 server output: Average latency with one server: 4999.32 seconds.
For multiple servers, there is lower latency as requests are distributed, reducing queue depth per server. This demonstrates how load balancing improves performance by concurrently executing request handling.
Sample multiple servers output: 
Average latency with 3 servers: 0.11 seconds 
Average latency with 2 servers: 22.37 seconds 

