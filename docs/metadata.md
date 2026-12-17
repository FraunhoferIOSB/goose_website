# Metadata

Each setup, scenario and sequence (see [Dataset Structure](dataset-structure.md)) is accompanied by a metadata file (metadata.yml), which follows a standardized [JSON schema](resources/metadata-scheme.json).

You can use an automated tool such as [ajv](https://www.npmjs.com/package/pajv) to verify the compliance of a `metadata.yml` file with the goose metadata specification:

``` bash
ajv validate --spec=draft2020 --strict-schema=log - -s ./metadata-scheme.json -d ./metadata.yml
```

Each sequence is annotated with additional metadata to allow easy filtering through the GOOSE-Database. Such metadata include tags for

- platform 
- environment 
- environment_dynamics 
- weather
- location
- sensors
- etc.


