# Lagom Control Zigbee updates

One update list for all our Zigbee modules. Add this to Zigbee2MQTT's `configuration.yaml` once, then restart it:

```yaml
ota:
  zigbee_ota_override_index_location: https://raw.githubusercontent.com/lagomcontrol/zigbee-ota/main/index.json
```

New versions then show up on Zigbee2MQTT's OTA page. The firmware files themselves are on each product's releases page.

Already using the address from the heat pump module's instructions? That one keeps working, so you don't need to change it.
