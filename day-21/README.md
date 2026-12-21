# Day 21: Topological Sort

## 做法

用 Kahn 算法对有向无环图（DAG）做拓扑排序：

1. 统计每个节点的入度。
2. 把入度为 0 的节点放入队列。
3. 依次取出节点加入结果，并把其邻居的入度减 1；邻居入度变为 0 时入队。
4. 若最终结果的节点数少于总节点数，说明图中存在环，抛出 `ValueError`。

时间复杂度 O(V + E)，空间复杂度 O(V)。

## 运行方法

```bash
python3 day-21/topological_sort.py
```

脚本内带 assert 自测（课程依赖排序、空图、单节点、链式图、环检测），全部通过时打印拓扑顺序和 `all tests passed`。
