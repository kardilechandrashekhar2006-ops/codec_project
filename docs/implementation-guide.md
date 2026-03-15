# Implementation Guide

This document provides a guide to the implementation of the personal firewall.

## Modules

*   `firewall.py`: The main script that intercepts and processes packets.
*   `rules.py`: Contains the logic for filtering packets based on the defined rules.
*   `logger.py`: Handles the logging of packet information.

## Configuration

The firewall rules are configured in the `config/rules.conf` file.
