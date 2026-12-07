"""datacloud-py-finops-spot-blended — Calculates blended Kubernetes cluster hourly cost mixing On-Demand and Spot nodes."""
def blended_hourly(od_nodes, od_rate, spot_nodes, spot_rate):
    return round(od_nodes * od_rate + spot_nodes * spot_rate, 4)
