from itertools import product

import networkx as nx


def parse(lines: list[str]) -> nx.Graph:
    graph = nx.Graph()
    for line in lines:
        node, connected_nodes_str = line.split("-")
        for connected_node in connected_nodes_str.split(","):
            graph.add_edge(node, connected_node)
    return graph


def get_wall_distances(graph: nx.Graph) -> dict[str, float]:
    wall_nodes = [node for node, degree in graph.degree if degree < 4]
    return nx.multi_source_dijkstra_path_length(graph, wall_nodes)


def part_1(graph: nx.Graph) -> str:
    wall_distances = get_wall_distances(graph)
    return max(wall_distances, key=lambda k: wall_distances[k])


def part_2(
    graph: nx.Graph,
    target: str = "2026",
    anchors: frozendict = frozendict({"1": (47, 30), "2": (29, 59), "3": (56, 35)}),
) -> str:
    wall_distances = get_wall_distances(graph)

    span = 2 * max(wall_distances.values())
    # Example: For anchor "1", x=47 is either on the left or right edge of an inner square
    # If on left, then x_min = 47 - 4 = 43 (our input: wall_distance=4)
    # If on right, then x_min = 47 + 4 - 40 = 11 (our input: span=40)
    possible_x_min = {x - wall_distances[idx] for idx, (x, _) in anchors.items()} | {
        x + wall_distances[idx] - span for idx, (x, _) in anchors.items()
    }
    possible_y_min = {y - wall_distances[idx] for idx, (_, y) in anchors.items()} | {
        y + wall_distances[idx] - span for idx, (_, y) in anchors.items()
    }

    # Find the x_min, y_min pair that works with all anchors
    x_min, y_min = next(
        (x0, y0)
        for x0, y0 in product(possible_x_min, possible_y_min)
        if all(
            min(x - x0, x0 + span - x, y - y0, y0 + span - y) == wall_distances[idx] for idx, (x, y) in anchors.items()
        )
    )

    coordinates_graph = nx.grid_2d_graph(range(x_min, x_min + span + 1), range(y_min, y_min + span + 1))

    # Pin anchor labels so the isomorphism can match our indices graph to the coordinates graph in the correct orientation
    for index, pos in anchors.items():
        graph.nodes[index]["anchor"] = f"anchor_{index}"
        coordinates_graph.nodes[pos]["anchor"] = f"anchor_{index}"
    mapping = nx.vf2pp_isomorphism(graph, coordinates_graph, node_label="anchor")

    return ",".join(map(str, mapping[target]))
