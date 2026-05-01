
from flask import Flask, render_template, request, redirect
from utils import get_healthy_servers, find_best_server, sort_servers

app = Flask(__name__)

servers = []  # store user input


@app.route("/", methods=["GET", "POST"])
def home():
    global servers

    if request.method == "POST":
        server_id = request.form["id"]
        status = request.form["status"]
        cpu = int(request.form["cpu"])
        latency = int(request.form["latency"])

        servers.append({
            "id": server_id,
            "status": status,
            "cpu": cpu,
            "latency": latency
        })

        return redirect("/")

    healthy = get_healthy_servers(servers)
    best = find_best_server(servers)
    sorted_servers = sort_servers(servers)

    return render_template(
        "index.html",
        servers=servers,
        healthy=healthy,
        best=best,
        sorted_servers=sorted_servers
    )


@app.route("/clear")
def clear():
    global servers
    servers = []
    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
