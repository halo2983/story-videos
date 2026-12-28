import json
M,K,V,X,_='M','kid','crag','rex',None
s=[
[(M,"In this town, everyone gets their own *sword.",.45)],            #0
[(M,"You pull it out of the *mountain.",.14)],                        #1
[(M,"The bigger the sword, the stronger you *are.",.18)],             #2
[(M,"The baker got one made of *fire.",.16)],                         #3
[(M,"Rex got one the size of a *bus.",.30)],                          #4
[(M,"Then it was *my turn.",.70)],                                    #5
[(M,"I got *this.",.75)],                                             #6
[(M,"The whole town laughed for an *hour.",.16)],                     #7
[(X,"What is that? A *toothpick?",.20)],                                  #8
[(K,"It's okay. I have *teeth.",.35)],                                 #9
[(M,"But nobody was looking at the *mountain.",.75)],                 #10
[(M,"He stood *up.",1.30)],                                           #11
[(M,"Everybody pulled out their *swords.",.20)],                      #12
[(M,"Everybody's sword *broke.",.55)],                                #13
[(V,"Who pulled it *out?",.45)],                                      #14
[(M,"They all pointed at *me.",.35)],                                 #15
[(K,"Oh. *Great.",.35)],                                              #16
[(V,"That little sword held me down for a thousand *years.",.30)],    #17
[(M,"Nobody was laughing *now.",.40)],                                #18
[(_,"",1.70)],                                                        #19 the fist comes down, the tiny sword stops it
[(M,"Then the rust fell *off.",.45)],                                 #20
[(M,"And my eyes went the color of the *blade.",2.10)],               #21 aura
[(_,"",1.60)],                                                        #22 the real sword reaches the clouds
[(V,"No. Not *again.",.30)],                                          #23
[(_,"",1.50)],                                                        #24 dash
[(_,"",2.60)],                                                        #25 three cuts
[(K,"Go back to bed, *sir.",.60)],                                    #26
[(_,"",2.20)],                                                        #27 the last cut
[(M,"And the mountain sat back *down.",.95)],                         #28
[(M,"I put the sword back where I *found it.",.45)],                  #29
[(M,"So now I'm the only one in town without a *sword.",.35)],        #30
[(X,"So you have *nothing?",.25)],                                    #31
[(K,"*Yep.",.45)],                                                   #32
[(M,"But every time I walk past that *mountain.",.12)], #33
[(M,"He pretends to be *asleep.",2.10)],                              #34
]
json.dump(dict(title="In this town, everyone gets their own sword",gap=.10,voices=dict(M=[3,1.42,1.0],kid=[3,1.10,1.0],crag=[9,1.10,.72],rex=[7,1.22,1.0]),shots=s),open('story.json','w'))
