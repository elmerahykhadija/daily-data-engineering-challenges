"""
Meta/Facebook Matching Users Pairs
Meta's HR analytics team wants to find employees who could be paired for a cross-level mentorship program based on shared background. Find all pairs of employees who are based in the same location, are the same gender, are different ages, and are at different seniority levels (one senior, one non-senior).


For every valid match between a senior and a non-senior employee, output both orderings of the pair - once with the senior employee listed first, and once with the non-senior employee listed first.


Output the ID of the first employee and the ID of the second employee in each pair.
"""
# Import your libraries
import pyspark
from pyspark.sql import functions as F
# Start writing code
df=facebook_employees.alias("e1").join(
    facebook_employees.alias("e2"),
    ((F.col("e1.location")==F.col("e2.location"))&(F.col("e1.age")!=F.col("e2.age")) & (F.col("e1.gender")==F.col("e2.gender"))&(F.col("e1.is_senior")!=F.col("e2.is_senior"))),
    how="inner"
    ).select(["e1.id","e2.id"])

# To validate your solution, convert your final PySpark df to a pandas df
df.toPandas()