# Current local server summary

The previous local server was a Python standard-library HTTP server on port 8765 with a browser UI, JSON persistence, check-ins, commitments, session records, an assessment schema, and an ntfy reminder experiment. It was manually started with PowerShell and had no durable supervisor, no authentication layer of its own, and no reliable operation while the host was offline.

The previous UI had six assessment sections: coaching agreement, life context, financial picture, behavior/motivation, WHO-5 well-being, and CFPB financial well-being. It calculated WHO-5 and CFPB baseline scores and stored them locally.

This Home Assistant port changes the runtime contract:

- Home Assistant supervises the process and persists `/data`.
- Home Assistant Ingress supplies authenticated web access.
- Home Assistant notify services deliver phone reminders.
- Home Assistant conversation can provide the talk channel.
- Content, research, and operating rules are bundled in the image rather than discovered from a developer workstation.
