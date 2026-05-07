FROM python:3.11-slim

WORKDIR /baranets_M2

COPY env_var.py 1_baranets.py ./

CMD /bin/bash