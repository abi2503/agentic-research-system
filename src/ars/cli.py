import argparse
from ars.state import AgentState
from ars.graphs.graph_v1 import build_graph

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--q", "--query", required=True)
    args = parser.parse_args()

    graph = build_graph()
    result = graph.invoke(AgentState(user_query=args.q))
    print(result.final_report)

if __name__ == "__main__":
    main()
