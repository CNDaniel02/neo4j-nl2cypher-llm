import py2neo
import pandas as pd

graph = py2neo.Graph("bolt://localhost:7687", auth=("neo4j", "password"))

if __name__ == '__main__':
    # clean the database
    graph.run("MATCH (n) DETACH DELETE n")

    # import data
    df = pd.read_excel("data-v11.xlsx")
    # 'Time', 'System', 'Incident', 'Account', 'Level', 'Reason', 'Loss'
    for index,row in df.iterrows():
        cql = f"merge (t:Time {{name:'{row['Time']}'}})"
        cql += f"merge (s:System {{name:'{row['System']}'}})"
        cql += f"merge (i:Incident {{name:'{row['Incident']}'}})"
        cql += f"merge (a:Account {{name:'{row['Account']}'}})"
        cql += f"merge (le:Level {{name:'{row['Level']}'}})"
        cql += f"merge (r:Reason {{name:'{row['Reason']}'}})"
        cql += f"merge (lo:Loss {{name:'{row['Loss']}'}})"

        cql += "merge (i)-[:Time]->(t)"
        cql += "merge (i)-[:System]->(s)"
        cql += "merge (i)-[:Account]->(a)"
        cql += "merge (i)-[:Level]->(le)"
        cql += "merge (i)-[:Reason]->(r)"
        cql += "merge (i)-[:Loss]->(lo)"

        graph.run(cql)
        print("Importing data to Neo4j: ", index+1, " / ", len(df))