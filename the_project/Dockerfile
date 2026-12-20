# --- Build stage: compile with the full JDK ---
FROM eclipse-temurin:21-jdk AS build
WORKDIR /src
COPY TodoApp.java .
RUN javac -d /out TodoApp.java

# --- Runtime stage: only the JRE and the compiled classes ---
FROM eclipse-temurin:21-jre
WORKDIR /app
COPY --from=build /out/ .

# Run as an unprivileged user.
RUN useradd --create-home --uid 10001 appuser
USER appuser

# Default port; override with `docker run -e PORT=...`.
ENV PORT=8080
EXPOSE 8080

# Exec form so the JVM is PID 1 and gets SIGTERM from `docker stop`.
CMD ["java", "TodoApp"]

