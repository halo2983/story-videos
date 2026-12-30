import json
M,K,V,O,_='M','kid','deep','old',None
s=[
[(M,"In this town, nobody fishes after *sunset.",.75)],               #0
[(M,"Because after sunset, something fishes *back.",.95)],            #1
[(M,"The hooks come down from the *clouds.",.30)],                    #2
[(M,"And they always know what you *want.",.45)],                     #3
[(M,"The baker saw a giant *cake.",.95)],                             #4
[(M,"My teacher saw a day *off.",.95)],                               #5
[(M,"And then it took my *dog.",1.05)],                                #6
[(K,"Okay. *No.",.45)],                                               #7
[(M,"So I got my grandpa's old fishing *rod.",.20)],                  #8
[(O,"Kid! That's for *goldfish!",.20)],                               #9
[(K,"It'll *do.",.45)],                                               #10
[(M,"Then it sent down a hook for *me.",.40)],                        #11
[(M,"With my dog's collar on *it.",.55)],                             #12
[(M,"Bad *idea.",.50)],                                               #13
[(M,"My eyes went the color of deep *water.",2.35)],                  #14 aura
[(_,"",1.80)],                                                        #15 he casts, the line snaps tight
[(_,"",2.90)],                                                        #16 the clouds tear, it falls out
[(V,"Do you know how big I *am?",.30)],                               #17
[(K,"Not *yet.",.50)],                                                #18
[(_,"",3.00)],                                                        #19 it runs, he skis over the lake
[(_,"",1.90)],                                                        #20 heels in, wall of water
[(_,"",3.10)],                                                        #21 over his head and down
[(M,"Everybody came back *out.",1.10)],                                #22
[(M,"Then I *measured him.",.45)],                                    #23
[(K,"Too *small.",.40)],                                              #24
[(V,"Too *what?",.40)],                                               #25
[(K,"Town rule. The small ones go *back.",.35)],                      #26
[(_,"",3.00)],                                                        #27 the throw
[(M,"Now the hooks still come down after *sunset.",.25)],             #28
[(M,"But only to say *sorry.",1.20)],                                  #29
[(K,"*Don't.",2.40)],                                                 #30
]
json.dump(dict(title="In this town, nobody fishes after sunset",gap=.10,voices=dict(M=[3,1.42,1.0],kid=[3,1.10,1.0],deep=[9,1.08,.70],old=[1,1.25,.94]),shots=s),open('story.json','w'))
