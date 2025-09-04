-- $ID$
-- TPC-H/TPC-R Local Supplier Volume Query (Q5)
-- Functional Query Definition
-- Approved February 1998
SELECT
  n_name,
  SUM(l_extendedprice * (1 - l_discount)) AS revenue
FROM
  tcph_test.customer
  INNER JOIN tcph_test.orders ON c_custkey = o_custkey
  INNER JOIN tcph_test.lineitem ON l_orderkey = o_orderkey
  INNER JOIN tcph_test.supplier ON l_suppkey = s_suppkey AND c_nationkey = s_nationkey
  INNER JOIN tcph_test.nation ON s_nationkey = n_nationkey
  INNER JOIN tcph_test.region ON n_regionkey = r_regionkey
WHERE
  r_name = 'ASIA'
  AND o_orderdate >= DATE '1994-01-01'
  AND o_orderdate < DATE '1994-01-01' + INTERVAL '1' YEAR
GROUP BY
  n_name
ORDER BY
  revenue DESC;
