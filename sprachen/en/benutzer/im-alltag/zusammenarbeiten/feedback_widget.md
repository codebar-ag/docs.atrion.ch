---
modul: feedback_widget
version: 20.0.1.3.0
quelle: f191fce9
description: "Feedback app in atrion: report a problem or a wish straight from atrion, with a message and a picture of the page you are on."
---

# Feedback

Report a problem or a wish straight from atrion, with a message and a picture of the page you are on.

## Purpose

Feedback arrives with everything needed to follow it up: who sent it, on which page and with which error messages. You do not have to explain anything that can be seen in the picture.

## Installation

The setup installs the app as soon as the key from codebar is there; you do not have to do anything.

## Features

| Feature | Where |
|---|---|
| Send feedback | Button in the corner of the interface, as soon as you are signed in and have a valid email address |

## Settings

Under **Settings › General Settings › Feedback › Configure** you find the **Project key** you received from codebar. Without a key the button is hidden. There you also choose the **Colour** of the button (black, white or a colour code such as #FF7A1A; empty means the colour of the project at codebar) and the **Position**, bottom left or bottom right, and under **Shown to** who sees the button: everyone who is signed in (this is how atrion sets it up) or only people with the **Feedback / User** role.

## Access rights

Everyone who is signed in and has a valid email address, unless **Shown to** restricts it, can send feedback; the address goes with the feedback so that codebar can reply. Without an email address, on the login page and on the website the button does not appear. People with the **Feedback / Manager** role change the settings; the administration has it from the start.
