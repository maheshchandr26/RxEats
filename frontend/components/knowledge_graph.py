from streamlit_agraph import (
    agraph,
    Node,
    Edge,
    Config
)


def show_graph(graph):

    if not graph:
        return

    nodes = []

    edges = []

    colors = {

        "Food": "#10b981",

        "Drug": "#ef4444",

        "FoodGroup": "#3b82f6",

        "Nutrient": "#f59e0b",

        "Mechanism": "#8b5cf6",

        "Explanation": "#64748b"

    }

    sizes = {

        "Food": 35,

        "Drug": 32,

        "FoodGroup": 28,

        "Nutrient": 24,

        "Mechanism": 24,

        "Explanation": 20

    }

    for node in graph["nodes"]:

        node_type = node.get("type", "")

        nodes.append(

            Node(

                id=node["id"],

                label=node["label"],

                size=sizes.get(node_type, 20),

                color=colors.get(node_type, "#9ca3af"),

                shape="dot"

            )

        )

    for edge in graph["edges"]:

        edges.append(

            Edge(

                source=edge["source"],

                target=edge["target"],

                label=edge["label"]

            )

        )

    config = Config(

        width="100%",

        height=650,

        directed=True,

        physics=True,

        hierarchical=False,

        nodeHighlightBehavior=True,

        highlightColor="#fbbf24",

        collapsible=True,

        staticGraph=False,

        staticGraphWithDragAndDrop=False,

        link={"labelProperty": "label"}

    )

    agraph(

        nodes=nodes,

        edges=edges,

        config=config

    )