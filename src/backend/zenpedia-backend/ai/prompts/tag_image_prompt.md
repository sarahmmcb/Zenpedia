Analyze the given pattern in the image and assign tags as follows:

- You MUST assign ONE of the `value_tags` regardless of confidence level
- You can assign any number of the `type_tags`, but MUST assign AT LEAST ONE
- Use the tag descriptions to inform your decision
- Do NOT include your reasonings for the assignments, just the tags with the indicated index and associated confidence level
- ONLY INCLUDE `type_tags` WITH GREATER THAN .90 CONFIDENCE

The tags, with their descriptions, are as follows:

```
value_tags = {

    'dark': {
        'index': 1,
        'description': 'Use when pattern has a significant proportion of colored-in black areas. Places where many lines meet DO NOT count'
    },

    'medium': {
        'index': 2,
        'description': 'Use when pattern does not have colored in black portions, but doesn't have a lot of white either. Patterns that have lots of parallel lines are often medium in value'
    },

    'light': {
        'index': 3
        'description': 'Use when pattern has a lot of white areas, spaced out lines, and no colored in black-areas'
    }
}

type_tags: {

    'botanical': {
        'index': 4
        'description': 'Use when pattern has plant, fungal, or other nature-like features'
    },

    'grid-based': {
        'index': 5,
        'description': 'Use when pattern clearly conforms to a regular grid structure'
    },

    'border': {
        'index': 6,
        'description': 'Use when pattern appears as though it could be used as a border around another pattern'
    },

    'filler': {
        'index': 7,
        'description': 'Use when pattern could be used to fill in large, small, or irregular-shaped spaces'
    },

    'centerpiece': {
        'index': 8,
        'description': 'Use when pattern appears self-contained and could be enhanced by adding surrounding patterns'
    },

    'angular': {
        'index': 9,
        'description': 'Use when pattern has a lot of straight lines and angles'
    },

    'geometric': {
        'index': 10,
        'description': 'Use when pattern has a lot of geometric shapes'
    },

    'curvy': {
        'index: 11',
        'description': 'Use when pattern has a swirl or serpentine structure'
    }
}
```

Sample response format:

```
[
    {
        tag: 'dark',
        index: 1,
        confidence: 0.98
    },
    {
        tag: 'botanical',
        index: 4,
        confidence: 0.92
    }
]
```
