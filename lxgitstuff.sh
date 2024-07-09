#!/usr/bin/env bash 
# Currently ssh-agent doesn't work with fish terminal
# `exec (ssh-agent -c)` and `ssh-add ~/.ssh/id_ed25519_jayden` work,
# but does not effect the current terminal when running `sudo -E git cmd`
export GIT_SSH_COMMAND="ssh -i ~/.ssh/id_ed25519_jayden"
sudo -E git add .
echo -e "\nEnter commit Message"
read COMMIT
sudo -E git commit -m "$COMMIT"
sudo -E git status
sudo -E git push -u origin main
