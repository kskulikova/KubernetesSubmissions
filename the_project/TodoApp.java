import com.sun.net.httpserver.HttpExchange;
import com.sun.net.httpserver.HttpServer;

import java.io.IOException;
import java.io.OutputStream;
import java.net.InetSocketAddress;
import java.nio.charset.StandardCharsets;

/**
 * Minimal HTTP server using only the JDK.
 * The port comes from the PORT environment variable (default 8080).
 */
public class TodoApp {

    private static final int DEFAULT_PORT = 8080;

    public static void main(String[] args) throws IOException {
        int port = resolvePort(System.getenv("PORT"));

        HttpServer server = HttpServer.create(new InetSocketAddress(port), 0);
        server.createContext("/", TodoApp::handle);
        server.start();

        // Report the port actually bound (matters if PORT=0 asks for any free port).
        System.out.println("Server started in port " + server.getAddress().getPort());

        Runtime.getRuntime().addShutdownHook(new Thread(() -> server.stop(0)));
    }

    private static int resolvePort(String value) {
        if (value == null || value.isBlank()) {
            return DEFAULT_PORT;
        }
        try {
            int port = Integer.parseInt(value.trim());
            if (port < 0 || port > 65535) {
                throw new NumberFormatException();
            }
            return port;
        } catch (NumberFormatException e) {
            System.err.println("Invalid PORT value: '" + value + "' (expected 0-65535)");
            System.exit(1);
            return -1; // unreachable
        }
    }

    private static void handle(HttpExchange exchange) throws IOException {
        byte[] body = "Hello from the Java server!\n".getBytes(StandardCharsets.UTF_8);
        exchange.getResponseHeaders().set("Content-Type", "text/plain; charset=utf-8");
        exchange.sendResponseHeaders(200, body.length);
        try (OutputStream out = exchange.getResponseBody()) {
            out.write(body);
        }
    }
}

