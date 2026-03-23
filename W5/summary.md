a summary of my observations

- few shot made no difference in anything
- all permutations got the same score, that being
```
Precision: 0.50 
Recall: 0.25 
F1-score: 0.33
```
- quantized seems to have taken less memory to preform, as i got a warning with the standard models that parts of the model needed to run off my cpu instead.
- quantized also took significantly less time, seemed to be about a minute or two difference (though this could be due to me running out of VRAM on the standard model).