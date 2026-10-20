# Base image
FROM python:3.11-slim

# Create a non-root user (pass USER_UID and USER_GID as args with build commands!)
ARG USERNAME=user
ARG USER_UID
ARG USER_GID


RUN groupadd --gid $USER_GID $USERNAME \
  && useradd -s /bin/bash --uid $USER_UID --gid $USER_GID -m $USERNAME \
  # Add sudo support for the non-root user
  && apt-get update \
  && apt-get install -y sudo \
  && echo $USERNAME ALL=\(root\) NOPASSWD:ALL > /etc/sudoers.d/$USERNAME\
  && chmod 0440 /etc/sudoers.d/$USERNAME \
  && rm -rf /var/lib/apt/lists/*

# Give new user rights to its own home dir
RUN chown $USER_UID:$USER_GID /home/$USERNAME

# Use default bashrc for user + add bin
RUN cp /etc/skel/.bashrc /home/$USERNAME
RUN echo 'export PATH="$HOME/.local/bin:$PATH"' >> /home/user/.bashrc

# Install other dependencies
RUN apt-get update && apt-get install -y \
    lsof \
    git \
    build-essential libpq-dev \
    curl gpg \
    tk-dev \
    x11-apps --fix-missing

# Use non-root user for rest of the setup
USER $USERNAME

# Install python packages
COPY requirements.txt .
RUN pip install -r requirements.txt

