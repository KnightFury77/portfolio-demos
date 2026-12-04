# Portfolio demos

Four small demo projects. The businesses in them are made up; none of this is client work. Built with AI coding tools.

| Project | What it is | Run it |
|---|---|---|
| [clinic-landing](clinic-landing/) | Mobile-friendly page for a dental clinic: services, hours and a checked appointment form that previews a WhatsApp message | open `index.html` |
| [cafe-ordering](cafe-ordering/) | WhatsApp ordering: a customer builds an order request that staff can review | open `index.html` |
| [sales-dashboard](sales-dashboard/) | Python script that turns a sales CSV into a one-file dashboard, no libraries needed | `python dashboard.py sales.csv dashboard.html` |
| [voice-restaurant](voice-restaurant/) | AI phone assistant for a restaurant, tested with simulated calls | see its README |

![Clinic](screenshots/clinic.png)
![Café](screenshots/cafe.png)
![Dashboard](screenshots/dashboard.png)

## WhatsApp demo mode

The clinic and café pages ship in demo mode: they show the message and a copy button, and cannot send anything.

For a real business, set `WHATSAPP_NUMBER` near the top of the script in that page's `index.html` to the number with country code, digits only. Also replace the sample name, prices, hours, address and the demo labels.

Add `?demo` to the café URL to start with a sample order.

## Online preview

- [Dental clinic](https://knightfury77.github.io/portfolio-demos/clinic-landing/)
- [Café WhatsApp ordering](https://knightfury77.github.io/portfolio-demos/cafe-ordering/)
