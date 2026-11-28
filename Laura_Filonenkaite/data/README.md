# Project: Glucose level fluctuations


### Motivation

#### Scientists have proven that even healthy people experience glucose level fluctuations. The issue here is that after a big spike comes sudden drop in glucose level, that is the reason of brain fog and fatigue , energy deficit, and... hunger (do you feel lazy and sleepy after lunch, want sth sweet?).

Your mitochondria, the little factories inside each of your cells that create energy, get overwhelmed. When a mountain of glucose arrives too quickly, they shut down and can't make energy efficiently anymore. Your body starts glycating. 
Think of cooking a chicken: it goes from pink to brown. That same process happens to us, from the inside out, with every glucose spike. It ages our cells, our organs, our skin. Your pancreas releases insulin to bring glucose levels back down, storing some of that excess into your fat cells.
Then, after the spike, comes the drop. That drop activates the craving center of your brain, which tells you: eat a cookie. Sound familiar?

It was to me. If you are interested, definitely read "Glucose Revolution", or look for some more info here: https://www.glucosegoddess.com/?pb=0

## Data
Data comes in csv files. From the glucometer i get ugly csv file. The code converting_data.py in data folder makes it simplier. User only needs user file. There, in noted places, change data file names.

### Running 
1) Open folder user, file user.py
2) Change the data file (marked)
3) Change the name of the graphs that you will obtain


### Results
1) Provides you a table of detected glucose spikes (compares the max values, duration, meals)
2) Saves full period glucose fluctuation graph
3) Provides comparison tables, when you eated the same foods (to compare the effect of salad and daytime)
4) Allows to choose to plot glucose fluctuations of a particular day


### Summary
I have confirmed that salads before meal make huge difference. I have understood how certain foods affect my glucose levels (eg. I was shocked when noticed that normal lunch causes smaller spike than one apple). The biggest spike was (as expected) detected after eating pancakes on the Nov 27th.


