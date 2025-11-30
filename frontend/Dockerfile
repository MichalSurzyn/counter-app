FROM nginx:alpine

# Skopiuj pliki
COPY index.html /usr/share/nginx/html/index.html
COPY nginx.conf /etc/nginx/conf.d/default.conf

# Stwórz katalogi dla Nginx'a (potrzebne do działania bez roota)
RUN mkdir -p /var/cache/nginx /var/run/nginx && \
    chown -R nginx:nginx /var/cache/nginx /var/run/nginx /etc/nginx && \
    touch /var/run/nginx.pid && \
    chown nginx:nginx /var/run/nginx.pid

# Zmień na użytkownika nginx (non-root)
USER nginx

# Expose port (wewnętrznie)
EXPOSE 80