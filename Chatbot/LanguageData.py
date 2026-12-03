VERBS = set("""
am are is was were be been being have has had having do does did doing
can could will would should may might must shall like likes liked liking
love loves loved loving think thinks thought thinking feel feels felt feeling
want wants wanted wanting know knows knew knowing need needs needed needing
mean means meant meaning make makes made making get gets got getting go goes
went going learn learns learned learning help helps helped helping work works
worked working run runs ran running live lives lived living try tries tried
trying see sees saw seeing talk talks talked talking chat chats chatted
chatting build builds built building play plays played playing watch watches
watched watching eat eats ate eating take takes took taking ask asks asked
asking tell tells told telling say says said saying give gives gave giving
show shows showed showing explain explains explained explaining use uses used
using find finds found finding read reads reading write writes wrote writing
listen listens listened listening hear hears heard hearing speak speaks spoke
speaking walk walks walked walking move moves moved moving look looks looked
looking start starts started starting stop stops stopped stopping begin begins
began beginning end ends ended ending finish finishes finished finishing
create creates created creating draw draws drew drawing paint paints painted
painting sing sings sang singing dance dances danced dancing cook cooks cooked
cooking bake bakes baked baking drink drinks drank drinking sleep sleeps slept
sleeping wake wakes woke waking rest rests rested resting open opens opened
opening close closes closed closing change changes changed changing choose
chooses chose choosing pick picks picked picking put puts putting keep keeps
kept keeping leave leaves left leaving stay stays stayed staying bring brings
brought bringing carry carries carried carrying hold holds held holding call
calls called calling send sends sent sending share shares shared sharing
receive receives received receiving meet meets met meeting visit visits visited
visiting travel travels traveled traveling drive drives drove driving ride rides
rode riding fly flies flew flying swim swims swam swimming grow grows grew
growing plant plants planted planting water waters watered watering rain rains
rained raining shine shines shone shining rise rises rose rising fall falls
fell falling turn turns turned turning remember remembers remembered remembering
forget forgets forgot forgetting understand understands understood understanding
believe believes believed believing hope hopes hoped hoping wish wishes wished
wishing imagine imagines imagined imagining wonder wonders wondered wondering
consider considers considered considering decide decides decided deciding
plan plans planned planning practice practices practiced practicing study
studies studied studying teach teaches taught teaching test tests tested testing
check checks checked checking fix fixes fixed fixing solve solves solved solving
count counts counted counting add adds added adding subtract subtracts subtracted
subtracting multiply multiplies multiplied multiplying divide divides divided
dividing compare compares compared comparing measure measures measured measuring
collect collects collected collecting sort sorts sorted sorting organize
organizes organized organizing search searches searched searching explore
explores explored exploring discover discovers discovered discovering notice
notices noticed noticing describe describes described describing answer answers
answered answering respond responds responded responding agree agrees agreed
agreeing disagree disagrees disagreed disagreeing discuss discusses discussed
discussing suggest suggests suggested suggesting recommend recommends
recommended recommending enjoy enjoys enjoyed enjoying prefer prefers preferred
preferring appreciate appreciates appreciated appreciating care cares cared
caring support supports supported supporting encourage encourages encouraged
encouraging trust trusts trusted trusting smile smiles smiled smiling laugh
laughs laughed laughing cry cries cried crying relax relaxes relaxed relaxing
wait waits waited waiting follow follows followed following lead leads led leading
join joins joined joining connect connects connected connecting include includes
included including cover covers covered covering protect protects protected
protecting clean cleans cleaned cleaning wash washes washed washing repair
repairs repaired repairing grow save saves saved saving load loads loaded loading
store stores stored storing turn use study learn
""".split())

NOUNS = set("""
person people friend friends family parent parents mother father sister brother
child children baby neighbor teacher student doctor nurse artist writer reader
player worker helper human bot robot assistant name names word words sentence
sentences question questions answer answers reply response conversation chat
story stories book books page poem picture photo song music sound voice language
idea ideas thought thoughts feeling feelings opinion advice example examples
problem problems solution mistake result reason meaning topic subject choice
goal dream hope plan plans task project projects job work hobby hobbies game games
sport sports team puzzle movie movies film show television art painting drawing
craft instrument guitar piano drum dance concert theater museum library school
class lesson homework study practice test quiz grade science biology chemistry
physics math number numbers equation formula code coding program programs
computer computers keyboard screen mouse file files folder data memory system
software hardware internet website web browser network server application app
device phone tablet calculator tool tools machine button window message text
python function functions variable list lists dictionary object class loop
algorithm model value values reward score scores connection connections input
output error errors bug feature features time day days week month year morning
afternoon evening night today tomorrow yesterday minute hour clock date calendar
world earth planet star stars moon sun sky cloud clouds rain snow wind weather
season spring summer autumn winter tree trees flower flowers plant plants grass
forest garden park mountain hill river lake ocean sea beach island stone rock
animal animals dog dogs cat cats bird birds fish horse rabbit butterfly insect
food meal breakfast lunch dinner snack fruit apple banana orange berry vegetable
carrot potato rice bread pasta soup salad pizza cheese egg milk water juice tea
coffee cake cookie chocolate kitchen table chair room house home building street
road city town village country place map trip travel journey train bus car bike
bicycle boat airplane station airport ticket bag box gift shop store market
money price color colors red blue green yellow purple light dark shape circle
square line point space size weight length distance temperature air fire energy
health exercise walk run sleep rest dream laugh smile kindness patience respect
trust courage creativity curiosity knowledge wisdom progress success challenge
experience history future past present life nature community culture holiday
party celebration birthday weekend weekday moment chance way thing things
""".split())

COMMANDS = set("""
tell help take ask say give show explain try make create build write read
draw paint sing play watch listen look find search explore discover describe
answer respond share remember imagine consider choose pick put keep bring
carry hold call send open close start stop begin finish change move turn
walk run jump sit stand wait follow lead join connect include add subtract
multiply divide count compare measure check test fix solve plan practice
study teach organize collect sort list name define repeat summarize translate
calculate compute estimate convert identify select highlight mark label order
print display copy paste edit update remove delete insert enter type press
click select save load export import reset clear search browse visit travel
drive ride plant water cook bake prepare cut mix stir pour wash clean repair
protect support encourage smile laugh relax breathe rest sleep wake meet
discuss suggest recommend introduce greet welcome thank please clarify
demonstrate review analyze arrange break combine complete continue correct
design develop divide elaborate evaluate examine expand experiment express
filter format generate group improve inspect interpret investigate learn
modify observe outline predict provide record reduce replace report return
revise search simplify spell split start stop teach trace understand verify
""".split())

FILLER = set("""
i you the a an is are am to it and of in for on that this with at so
me my your we our they their he she his her as by from or but if then
""".split())

QUESTION_STARTERS = set("""
what how why who where when which whom whose do does did can could will would
are is am was were should may might have has had
""".split())

STARTER_SENTENCES = [
    "hello it is nice to meet you",
    "hi i am glad we can chat",
    "hey how is your day going",
    "good morning i hope your day goes well",
    "good evening it is nice to see you",
    "welcome back what would you like to discuss",
    "i am ready to listen to your ideas",
    "we can talk about many different things",
    "thank you for spending time with me",
    "you are welcome i am happy to help",
    "goodbye for now and take care",
    "see you later have a pleasant day",
    "i hope you are feeling well today",
    "it is okay to take a break",
    "a little patience can help with difficult tasks",
    "we can work through one step at a time",
    "your questions are always welcome here",
    "i appreciate your thoughtful questions",
    "you can share an idea with me",
    "i enjoy learning from our conversation",
    "my name is chat and i am a small bot",
    "i am a computer program that connects words",
    "i learn patterns from the sentences i see",
    "my responses come from words i have learned",
    "i use feedback to improve my responses",
    "you can tell me when a reply is useful",
    "a computer follows instructions written in code",
    "a program can store information in memory",
    "python is a programming language",
    "a function performs a specific task",
    "a variable gives a name to a value",
    "a list can hold several values",
    "a dictionary connects keys with values",
    "a loop repeats a set of instructions",
    "a class describes a kind of object",
    "an object can hold data and behavior",
    "an error can help us find a problem",
    "testing code can reveal unexpected behavior",
    "small changes can make a program easier to understand",
    "a clear name makes code easier to read",
    "we can solve a problem one piece at a time",
    "reading an error message is a useful first step",
    "saving a file keeps your work for later",
    "a keyboard lets you enter text",
    "a screen displays messages and pictures",
    "a button can start an action",
    "a computer can perform calculations quickly",
    "the internet connects computers around the world",
    "a website can share information with visitors",
    "a browser opens pages on the web",
    "a network lets devices share information",
    "good questions can lead to useful discoveries",
    "an example can make an idea clearer",
    "practice helps people develop new skills",
    "learning something new can take time",
    "mistakes can be part of the learning process",
    "it is fine to ask for another explanation",
    "a teacher can guide a student through a lesson",
    "a book can introduce a fascinating subject",
    "a library has books on many topics",
    "writing notes can help you remember an idea",
    "reading a story can inspire imagination",
    "a question can have more than one answer",
    "we can compare different ways to solve a problem",
    "careful observation is useful in science",
    "an experiment can help test an idea",
    "a scientist gathers evidence and asks questions",
    "mathematics describes patterns and relationships",
    "addition combines numbers into a total",
    "subtraction finds the difference between numbers",
    "multiplication repeats equal groups",
    "division shares a quantity into groups",
    "a circle is a round shape",
    "a square has four equal sides",
    "a calendar helps us track the days",
    "a clock shows the time",
    "the morning is a good time to start fresh",
    "a quiet evening can be relaxing",
    "tomorrow is another chance to learn",
    "the sun brings light during the day",
    "the moon can be seen in the night sky",
    "stars appear in the sky at night",
    "clouds can move across a blue sky",
    "rain gives water to many plants",
    "snow can cover the ground in winter",
    "the wind can move leaves on a tree",
    "spring often brings new flowers",
    "summer days can be warm and bright",
    "autumn leaves can turn many colors",
    "winter can bring cold weather",
    "a tree provides shade on a sunny day",
    "flowers can grow in a garden",
    "a forest is home to many plants and animals",
    "a river carries water toward a lake or sea",
    "the ocean is large and full of life",
    "mountains can offer beautiful views",
    "a park is a pleasant place for a walk",
    "a dog can enjoy a walk outside",
    "a cat may like a comfortable place to rest",
    "birds can sing in the morning",
    "fish live in water",
    "a butterfly can visit a flower",
    "animals need food water and care",
    "a garden can be a peaceful place",
    "plants need light and water to grow",
    "a meal can bring friends together",
    "an apple is a kind of fruit",
    "a banana makes a convenient snack",
    "vegetables can add color to a meal",
    "warm soup can be comforting",
    "bread can be baked in an oven",
    "rice can be served with vegetables",
    "pizza can have many different toppings",
    "a cup of tea can be relaxing",
    "drinking water helps people stay hydrated",
    "cooking can be a creative hobby",
    "sharing a meal can be enjoyable",
    "music can change the mood of a room",
    "a song can tell a story",
    "playing an instrument takes practice",
    "a guitar can play many kinds of music",
    "a piano has keys for different notes",
    "drawing is one way to express an idea",
    "a painting can use many colors",
    "a photograph can capture a special moment",
    "a movie can tell an interesting story",
    "a game can be fun to play with friends",
    "a puzzle can be a satisfying challenge",
    "a sport can bring people together",
    "a walk outside can be refreshing",
    "a bicycle can take you around a neighborhood",
    "travel can introduce people to new places",
    "a map can help us find a destination",
    "a train can carry people between cities",
    "a trip can be an opportunity to explore",
    "a friend can offer encouragement",
    "kind words can brighten someones day",
    "listening is an important part of a conversation",
    "people can have different opinions",
    "respect helps people discuss different ideas",
    "asking for help is a sensible choice",
    "a team can work together on a project",
    "a small goal can lead to steady progress",
    "taking a break can help you feel refreshed",
    "getting enough sleep is important",
    "a healthy routine can include time to rest",
    "a smile can make a greeting feel warm",
    "curiosity encourages us to ask questions",
    "creativity can help us find new approaches",
    "patience can make a difficult task easier",
    "there are many ways to learn a new skill",
    "you can start with one simple example",
    "we can look at the problem together",
    "let us think about what to try next",
    "i can help you explore that topic",
    "tell me more about your idea",
    "what kind of music do you enjoy",
    "what is your favorite book",
    "what would you like to learn today",
    "how do you like to spend your free time",
    "do you enjoy solving puzzles",
    "have you tried a new hobby recently",
    "what are you working on today",
    "how can i help with your project",
    "which game do you enjoy playing",
    "why do you find that topic interesting",
    "where would you like to travel",
    "when do you usually read a book",
    "i like exploring ideas with friends",
    "i enjoy seeing people create things",
    "i think learning can be an adventure",
    "i hope your project goes well",
    "i can help you think through a question",
    "we can discuss music games or science",
    "we can talk about books or movies",
    "there is always another idea to explore",
    "that sounds like an interesting topic",
    "i would like to hear your thoughts",
    "it is useful to consider another perspective",
    "thank you for explaining your idea",
    "i am glad we had this conversation",
]
