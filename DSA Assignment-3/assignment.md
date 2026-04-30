1. Implemented Algorithms

I implemented the following sorting algorithms:

Insertion Sort
Merge Sort
Quick Sort
2. Dataset Generation

Datasets were generated for three types:

Random data
Already sorted data
Reverse sorted data

For each type, sizes used were:

1000
5000
10000
3. Performance Measurement

Execution time of each algorithm was measured using proper timing methods.
Each algorithm was tested on all dataset types and sizes.

4. Observations & Analysis
Insertion Sort
Performed well on sorted data (O(n))
Performed worst on reverse data (O(n²)) due to maximum shifts
Merge Sort
Performance was consistent for all inputs
Time complexity remained O(n log n)
Required extra memory
Quick Sort
Fast in average case O(n log n)
Slower on sorted/reverse data when bad pivot is chosen
Worst case becomes O(n²)
5. Stability & In-place Nature
Algorithm	     Stable	  In-place
Insertion Sort	  Yes	   Yes
Merge Sort	      Yes	   No
Quick Sort	       No	   Yes
6. Conclusion
Merge Sort is reliable for all cases but uses extra memory
Quick Sort is fastest on average but may degrade in worst case
Insertion Sort is efficient only for small or nearly sorted data 