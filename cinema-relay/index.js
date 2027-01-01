import { DurableObject } from "cloudflare:workers";

// Passes pictures from the Live Screen page to the Minecraft server. Both sides connect to the same secret room.
export class Room extends DurableObject {
  async fetch(request) {
    const role = new URL(request.url).searchParams.get("role") === "server" ? "server" : "page";
    const [client, socket] = Object.values(new WebSocketPair());
    if (role === "server") {
      // A new connection of the server takes over from an old one.
      for (const old of this.ctx.getWebSockets("server")) old.close(1000, "replaced");
      this.ctx.acceptWebSocket(socket, ["server"]);
    } else if (!this.ctx.getWebSockets("server").length) {
      this.refuse(socket, "The server isn't connected with this link. Type /cinema live again and copy the new one.");
    } else if (this.ctx.getWebSockets("page").length) {
      this.refuse(socket, "Someone is live with this link already.");
    } else {
      this.ctx.acceptWebSocket(socket, ["page"]);
    }
    return new Response(null, { status: 101, webSocket: client });
  }

  refuse(socket, text) {
    socket.accept();
    socket.send(text);
    socket.close(1000, "refused");
  }

  webSocketMessage(socket, message) {
    const to = this.ctx.getTags(socket)[0] === "page" ? "server" : "page";
    for (const other of this.ctx.getWebSockets(to)) {
      try { other.send(message); } catch { /* it's closing */ }
    }
  }

  webSocketClose(socket, code) {
    if (this.ctx.getTags(socket)[0] === "page") {
      for (const other of this.ctx.getWebSockets("server")) {
        try { other.send("bye"); } catch { /* it's closing */ }
      }
    }
    try { socket.close(code === 1005 || code === 1006 ? 1000 : code, "bye"); } catch { /* closed already */ }
  }

  webSocketError(socket) {
    this.webSocketClose(socket, 1000);
  }
}

export default {
  async fetch(request, env) {
    const room = new URL(request.url).pathname.match(/^\/live\/([\w-]{24})$/);
    if (!room) return new Response("The cinema relay works! Now type this in game: /cinema relay " + new URL(request.url).host);
    if (request.headers.get("Upgrade") !== "websocket") return new Response("This link goes in the Live Screen page, not in the browser.", { status: 426 });
    return env.ROOM.get(env.ROOM.idFromName(room[1])).fetch(request);
  },
};
