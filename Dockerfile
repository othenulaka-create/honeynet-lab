FROM python:3.12-slim
RUN pip install --no-cache-dir cowrie==3.1.11 flask streamlit pandas
RUN useradd -m -u 1000 hp && mkdir -p /hp /data/my-honeypot/var/log/cowrie && chown -R hp:hp /hp /data
USER hp
WORKDIR /hp
RUN cowrie init
COPY config/cowrie.cfg config/userdb.txt etc/
COPY bait bait
RUN cp "$(python -c 'import cowrie,os;print(os.path.dirname(cowrie.__file__))')/data/fs.pickle" var/lib/cowrie/fs.pickle \
 && for f in passwords.txt backup.sh; do \
      fsctl var/lib/cowrie/fs.pickle "touch /root/$f $(wc -c < bait/$f)"; \
      fsctl var/lib/cowrie/fs.pickle "load /root/$f bait/$f"; \
    done
COPY *.py /app/
ENV HOME=/data
