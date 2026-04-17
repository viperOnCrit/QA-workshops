```

{
    "A": ["B", "C"],    ## cycle with B
    "B": ["D", "A","E"], ## cycle with A
    "C": ["F"],
    "D": ["G"],
    "E": ["E"],   ## self loop
    "F": ["I"],   
    "G": ["N"],
    "H": ["K"],
    "I": ["L"],
    "J": [],     ## disconnected
    "K": ["M"],
    "L": ["N"],
    "M": ["O"],  ## missing node
    "N": Fish    ## invalid structure
}
```