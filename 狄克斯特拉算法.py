"""""构建图"""
graph={}
graph['start']={}  #起点是一个散列表
graph['start']['a']=6
graph['start']['b']=2
graph['a']={}   #节点a也是一个散列表
graph['a']['fin']=1
graph['b']={}
graph['b']['a']=3
graph['b']['fin']=5
graph['fin']={}  #终点没有任何邻居

infinity=float('inf')
#创建开销表
costs={}
costs['a']=6
costs['b']=2
costs['fin']=infinity

#创建存储父节点的散列表
parents={}
parents['a']='start'
parents['b']='start'
parents['fin']=None

#创建存储已处理节点的数组
processed=[]

#/////////////////////////////////////////////////////////////////////////////////////////////////////////

#找出开销最小的节点
def find_lowest_cost_node(costs):
    lowest_cost=float('inf')
    lowest_cost_node=None
    for node in costs:
        cost=costs[node]
        if cost < lowest_cost and node not in processed:
            lowest_cost=cost
            lowest_cost_node=node
    return lowest_cost_node

#狄克斯特拉算法核心
node=find_lowest_cost_node(costs)
while node is not None:    #这个while循环在所有节点都被处理过后结束
    cost=costs[node]
    neighbors=graph[node]
    for n in neighbors:
        new_cost=cost + neighbors[n]     #此处neighbors=graph['b']，即neighbors[n]就是graph['b']['n']=3
        if new_cost < costs[n]:
            costs[n]=new_cost
            parents[n]=node
    processed.append(node)
    node=find_lowest_cost_node(costs)

print(costs['fin'])



    

