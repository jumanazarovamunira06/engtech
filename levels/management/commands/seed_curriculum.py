from django.core.management.base import BaseCommand

from levels.models import (
    Lesson,
    LessonProgress,
    LessonTask,
    PlacementQuestion,
    SpeakingStage,
    StageExamQuestion,
)
from users.models import Profile


# (raqam, bosqich raqami, savol, baholash yo‘riqnomasi, minimal gaplar)
PLACEMENT_QUESTIONS = [
    (1, 1, "Please introduce yourself. What is your name and where are you from?",
     "Ismi, yashash joyi va o‘zi haqida kamida 2 ta sodda, to‘liq gap.", 2),
    (2, 1, "What do you usually do in the morning?",
     "Kundalik ertalabki ishlarini present simpleda kamida 2 ta gap bilan aytishi.", 2),
    (3, 2, "What do you enjoy doing in your free time, and why?",
     "Qiziqishi va sababini kamida 3 ta bog‘langan gap bilan tushuntirishi.", 3),
    (4, 2, "Tell me about something interesting you did last week.",
     "Past simple ishlatib, voqeani kamida 4 ta izchil gap bilan aytishi.", 4),
    (5, 3, "What are your plans for the next year?",
     "Kelajak rejalari va sabablarini kamida 4 ta to‘liq gap bilan tushuntirishi.", 4),
    (6, 3, "Describe a difficult problem you faced and explain how you solved it.",
     "Muammo, harakat va natijani o‘tgan zamonda kamida 5 ta izchil gap bilan tushuntirishi.", 5),
    (7, 4, "Do you think technology makes life better? Why or why not?",
     "Aniq fikr, kamida 2 ta sabab va misolni 6 ta yoki undan ko‘p gapda berishi.", 6),
    (8, 4, "Compare studying online with studying in a classroom.",
     "Ikki usulning o‘xshash va farqli tomonlari, afzalligi va kamchiligini tushuntirishi.", 6),
    (9, 5, "Some people believe social media does more harm than good. What is your opinion?",
     "Pozitsiya, dalillar, misollar va qarshi fikrni kamida 8 ta tuzilgan gapda berishi.", 8),
    (10, 6, "If you could change one thing in the education system, what would you change and what results would you expect?",
     "Muammo, taklif, amalga oshirish yo‘li va kutilgan natijani kamida 10 ta aniq, bog‘langan gapda tushuntirishi.", 10),
]


def lesson(
    title,
    objective,
    grammar,
    phrases,
    roleplay,
    final_task,
):
    return {
        "title": title,
        "objective": objective,
        "grammar_focus": grammar,
        "key_phrases": phrases,
        "roleplay_scenario": roleplay,
        "final_task": final_task,
    }


STAGES = [
    (
        1,
        "Beginner",
        "Eng zarur kundalik gaplar va sodda suhbatlar.",
    ),
    (
        2,
        "Elementary",
        "Tanish mavzularda to‘liqroq kundalik muloqot.",
    ),
    (
        3,
        "Pre-Intermediate",
        "Tajriba, fikr va sabablarni bog‘lab tushuntirish.",
    ),
    (
        4,
        "Intermediate",
        "Murakkab vaziyatlarda ishonchli va izchil muloqot.",
    ),
    (
        5,
        "Upper-Intermediate",
        "Nozik fikrlar, dalillar va professional muloqot.",
    ),
    (
        6,
        "Advanced",
        "Murakkab va abstrakt mavzularda erkin nutq.",
    ),
]


CURRICULUM = {
    1: [
        lesson(
            "Greetings and Introductions",
            "Greet someone and introduce yourself in connected sentences.",
            "Be: I am; My name is; present simple",
            [
                "Hello, my name is ...",
                "I am from ...",
                "I live in ...",
                "Nice to meet you.",
            ],
            "The teacher and student meet for the first time.",
            "Introduce yourself naturally in at least four connected sentences.",
        ),
        lesson(
            "Personal Information",
            "Share age, studies, location and other basic personal details.",
            "Be, possessives and simple personal questions",
            [
                "I am ... years old.",
                "I study ...",
                "I live with ...",
                "My birthday is ...",
            ],
            "Complete a friendly student registration conversation.",
            "Give five important facts about yourself and answer a follow-up.",
        ),
        lesson(
            "Numbers, Time and Dates",
            "Say common numbers, clock times and dates clearly.",
            "What time; at; on; ordinal numbers",
            [
                "It is half past ...",
                "My class starts at ...",
                "It is on the ...",
                "Today is ...",
            ],
            "Arrange a class meeting using a date and time.",
            "Explain today’s date and three times that matter in your day.",
        ),
        lesson(
            "Family and Friends",
            "Describe family members and a close friend.",
            "Have/has; possessives; basic adjectives",
            [
                "There are ... people in my family.",
                "She is kind and ...",
                "He has ...",
                "We often ... together.",
            ],
            "Show a new friend a family photo and describe the people.",
            "Describe one family member and one friend in connected sentences.",
        ),
        lesson(
            "Daily Routine",
            "Describe a normal day from morning to evening.",
            "Present simple; sequence words; adverbs of frequency",
            [
                "I usually wake up at ...",
                "Then I ...",
                "After that, I ...",
                "I sometimes ...",
            ],
            "Compare morning routines with a classmate.",
            "Describe your usual day in at least six connected sentences.",
        ),
        lesson(
            "My Home",
            "Describe rooms, furniture and where things are.",
            "There is/are; in, on, next to, between",
            [
                "There is a ...",
                "There are ...",
                "It is next to ...",
                "My favourite room is ...",
            ],
            "Guide a visitor around your home.",
            "Describe your home and explain where five things are.",
        ),
        lesson(
            "Food and Drinks",
            "Talk about common food, drinks and simple meals.",
            "Countable nouns; some/any; like",
            [
                "I usually eat ...",
                "I would like some ...",
                "There is some ...",
                "My favourite food is ...",
            ],
            "Choose breakfast with a friend.",
            "Describe what you eat in a normal day and your favourite meal.",
        ),
        lesson(
            "Likes and Dislikes",
            "Express preferences and give simple reasons.",
            "Like/love/hate + noun or -ing; because",
            [
                "I really like ...",
                "I do not enjoy ...",
                "My favourite ... is ...",
                "I like it because ...",
            ],
            "Find shared interests with a new classmate.",
            "Discuss three things you like and two you dislike, with reasons.",
        ),
        lesson(
            "Weather and Clothes",
            "Describe weather and choose suitable clothes.",
            "It is; present continuous; should",
            [
                "It is sunny today.",
                "I am wearing ...",
                "You should take ...",
                "The weather is ...",
            ],
            "Help a friend prepare for today’s weather.",
            "Describe today’s weather and explain what people should wear.",
        ),
        lesson(
            "Places and Directions",
            "Name local places and give basic directions.",
            "Imperatives; prepositions of place; where is",
            [
                "Go straight.",
                "Turn left at ...",
                "It is opposite ...",
                "How can I get to ...?",
            ],
            "Help a visitor find a nearby place.",
            "Give clear directions from your home to a familiar place.",
        ),
        lesson(
            "Shopping Basics",
            "Ask about products, prices, sizes and quantities.",
            "How much/many; this/that; would like",
            [
                "How much is this?",
                "Do you have this in ...?",
                "I would like ...",
                "Can I try it on?",
            ],
            "Buy an item from a small shop.",
            "Complete a shopping conversation including price, size and payment.",
        ),
        lesson(
            "Beginner Real-Life Review",
            "Combine beginner skills in an everyday conversation.",
            "Review of beginner sentence patterns",
            [
                "Could you repeat that?",
                "I understand.",
                "I do not understand yet.",
                "Let me try again.",
            ],
            "Meet someone, make a simple plan and buy something together.",
            "Hold a short natural conversation combining at least four beginner topics.",
        ),
    ],
    2: [
        lesson(
            "Talking About Yesterday",
            "Describe completed activities from yesterday.",
            "Past simple: regular and common irregular verbs",
            [
                "Yesterday I ...",
                "Then I went ...",
                "I did not ...",
                "It was ...",
            ],
            "Tell a friend what happened yesterday.",
            "Describe yesterday from morning to evening in six connected sentences.",
        ),
        lesson(
            "Weekend Stories",
            "Tell a short story about a recent weekend.",
            "Past simple questions; sequence markers",
            [
                "Last weekend, I ...",
                "First ..., then ...",
                "After that ...",
                "Finally ...",
            ],
            "Exchange weekend stories with a friend.",
            "Tell a complete weekend story with a beginning, middle and ending.",
        ),
        lesson(
            "Future Plans",
            "Explain arrangements and intentions.",
            "Be going to; present continuous for plans",
            [
                "I am going to ...",
                "I am meeting ...",
                "I plan to ...",
                "Maybe I will ...",
            ],
            "Plan the next weekend with a classmate.",
            "Explain four plans for the next month and why they matter.",
        ),
        lesson(
            "Hobbies and Skills",
            "Discuss hobbies, abilities and learning goals.",
            "Can/cannot; good at; want to learn",
            [
                "I am good at ...",
                "I can ...",
                "I started ...",
                "I would like to learn ...",
            ],
            "Join a university hobby club.",
            "Describe a hobby, your current ability and a skill you want to learn.",
        ),
        lesson(
            "Study and Work",
            "Describe responsibilities, schedules and preferences.",
            "Have to; need to; present simple",
            [
                "I am responsible for ...",
                "I have to ...",
                "I usually work on ...",
                "The difficult part is ...",
            ],
            "Discuss a normal study or work day with a colleague.",
            "Explain your main responsibilities and one challenge in detail.",
        ),
        lesson(
            "Health and Simple Advice",
            "Describe common health problems and give basic advice.",
            "Should/should not; have got; imperatives",
            [
                "I have a headache.",
                "You should rest.",
                "You should not ...",
                "How long have you felt ...?",
            ],
            "The student asks a pharmacist for simple advice.",
            "Describe a health problem and respond to advice naturally.",
        ),
        lesson(
            "Transport and Commuting",
            "Explain how you travel and handle simple transport situations.",
            "By + transport; take; get on/off; comparatives",
            [
                "I usually go by ...",
                "It takes about ...",
                "Where should I get off?",
                "It is faster than ...",
            ],
            "Ask for help using public transport.",
            "Compare two ways of travelling to university or work.",
        ),
        lesson(
            "At a Restaurant",
            "Order food politely and respond to a waiter.",
            "Would like; can/could for requests",
            [
                "I would like ...",
                "Could I have ...?",
                "What do you recommend?",
                "Could we get the bill?",
            ],
            "The teacher is a waiter and the student is a customer.",
            "Complete a restaurant conversation from ordering to paying.",
        ),
        lesson(
            "Shopping Problems",
            "Explain a problem with a product and request a solution.",
            "Past simple; polite requests; too/enough",
            [
                "I bought this yesterday.",
                "It does not work.",
                "It is too ...",
                "Could I exchange it?",
            ],
            "Return or exchange a faulty product.",
            "Explain a product problem and negotiate a suitable solution.",
        ),
        lesson(
            "Invitations and Arrangements",
            "Invite someone, accept or decline politely, and arrange details.",
            "Would you like; shall; present continuous",
            [
                "Would you like to ...?",
                "That sounds great.",
                "I am afraid I cannot.",
                "What time shall we meet?",
            ],
            "Arrange a low-cost weekend activity.",
            "Invite a friend and agree on an activity, place and time.",
        ),
        lesson(
            "Comparing People and Places",
            "Make clear comparisons and explain preferences.",
            "Comparatives and superlatives",
            [
                "It is more ... than ...",
                "Both places are ...",
                "The biggest difference is ...",
                "I prefer ... because ...",
            ],
            "Choose between two cities or study locations.",
            "Compare two familiar places using at least five meaningful comparisons.",
        ),
        lesson(
            "Elementary Real-Life Review",
            "Combine elementary language in changing everyday situations.",
            "Review of past, future, requests and comparisons",
            [
                "Let me explain.",
                "What I mean is ...",
                "Could you say that again?",
                "In my opinion ...",
            ],
            "Plan a trip, solve a small problem and tell what happened.",
            "Maintain a multi-topic everyday conversation for several minutes.",
        ),
    ],
    3: [
        lesson(
            "Life Experiences",
            "Discuss experiences and ask meaningful follow-up questions.",
            "Present perfect and past simple",
            [
                "I have never ...",
                "I have already ...",
                "The first time I ...",
                "How long have you ...?",
            ],
            "Share memorable first-time experiences.",
            "Describe two experiences and explain when and why they mattered.",
        ),
        lesson(
            "Telling a Clear Story",
            "Build a detailed and coherent spoken story.",
            "Past continuous and past simple",
            [
                "While I was ...",
                "Suddenly ...",
                "At that moment ...",
                "In the end ...",
            ],
            "Tell a surprising story to a friend.",
            "Tell a story with setting, problem, reaction and result.",
        ),
        lesson(
            "Opinions and Reasons",
            "State an opinion and support it with reasons and examples.",
            "Opinion clauses; because, so, although",
            [
                "In my opinion ...",
                "The main reason is ...",
                "For example ...",
                "However ...",
            ],
            "Discuss whether students should study online.",
            "Give a balanced opinion with two reasons and one example.",
        ),
        lesson(
            "Advice and Possibilities",
            "Give thoughtful advice and discuss possible outcomes.",
            "Should, could, might, if",
            [
                "You could try ...",
                "If I were you ...",
                "It might help to ...",
                "One possible result is ...",
            ],
            "Help a friend solve a study problem.",
            "Respond to a difficult situation with three options and likely results.",
        ),
        lesson(
            "Problems and Solutions",
            "Explain causes and propose practical solutions.",
            "First conditional; cause-and-effect linkers",
            [
                "The problem is caused by ...",
                "If we ..., then ...",
                "One solution would be ...",
                "This could improve ...",
            ],
            "Solve a recurring problem in a student group.",
            "Present a problem, its causes and two realistic solutions.",
        ),
        lesson(
            "Technology in Daily Life",
            "Discuss benefits, drawbacks and personal technology habits.",
            "Present perfect; relative clauses; contrast",
            [
                "Technology allows us to ...",
                "One disadvantage is ...",
                "The app that I use most ...",
                "On the other hand ...",
            ],
            "Recommend a useful app while discussing its risks.",
            "Evaluate one technology using benefits, drawbacks and an example.",
        ),
        lesson(
            "Environment and Habits",
            "Discuss environmental habits and realistic change.",
            "Quantifiers; passive introduction; conditionals",
            [
                "Too much ... is used.",
                "We could reduce ...",
                "If more people ..., ...",
                "A practical first step is ...",
            ],
            "Plan a greener university week.",
            "Explain three environmental habits and propose a realistic improvement.",
        ),
        lesson(
            "Culture and Traditions",
            "Describe a tradition and explain its meaning.",
            "Relative clauses; used to; passive forms",
            [
                "It is celebrated when ...",
                "People usually ...",
                "It represents ...",
                "Compared with ...",
            ],
            "Explain an Uzbek tradition to an international visitor.",
            "Describe a tradition, its history, activities and importance.",
        ),
        lesson(
            "Goals and Progress",
            "Discuss long-term goals, obstacles and progress.",
            "Present perfect continuous; future forms",
            [
                "I have been working on ...",
                "My long-term goal is ...",
                "The main obstacle is ...",
                "My next step will be ...",
            ],
            "Have a progress meeting with a mentor.",
            "Explain one important goal, progress, difficulty and next actions.",
        ),
        lesson(
            "News and Events",
            "Summarize an event and distinguish facts from reactions.",
            "Reported speech introduction; passive voice",
            [
                "According to ...",
                "It was reported that ...",
                "The event happened because ...",
                "My reaction was ...",
            ],
            "Tell a friend about a recent news story.",
            "Summarize an event, explain its cause and give your reaction.",
        ),
        lesson(
            "Social Situations",
            "Handle misunderstandings and polite social interaction.",
            "Indirect questions; polite modals",
            [
                "Could you clarify ...?",
                "I may have misunderstood.",
                "What I meant was ...",
                "I appreciate that, but ...",
            ],
            "Resolve a misunderstanding with a classmate.",
            "Clarify a misunderstanding and reach a polite agreement.",
        ),
        lesson(
            "Pre-Intermediate Review",
            "Sustain a connected conversation using stories, opinions and solutions.",
            "Integrated pre-intermediate grammar",
            [
                "To begin with ...",
                "As a result ...",
                "From my experience ...",
                "Overall ...",
            ],
            "Discuss a personal challenge and a related social issue.",
            "Speak for several connected minutes while responding to follow-ups.",
        ),
    ],
    4: [
        lesson(
            "Detailed Personal Narratives",
            "Tell engaging narratives with relevant detail and reflection.",
            "Narrative tenses and discourse markers",
            [
                "Looking back ...",
                "What happened next was ...",
                "I had already ...",
                "The experience taught me ...",
            ],
            "Share a formative experience in an interview.",
            "Deliver a structured personal narrative and reflect on its impact.",
        ),
        lesson(
            "Balanced Discussion",
            "Present and evaluate more than one side of an issue.",
            "Concession and contrast clauses",
            [
                "There are valid arguments on both sides.",
                "While it is true that ...",
                "Nevertheless ...",
                "On balance, I believe ...",
            ],
            "Discuss remote education with someone who disagrees.",
            "Present a balanced position with evidence, concession and conclusion.",
        ),
        lesson(
            "Cause, Effect and Evidence",
            "Explain complex causes, consequences and supporting evidence.",
            "Causative linkers; hedging",
            [
                "This is largely due to ...",
                "A likely consequence is ...",
                "The evidence suggests ...",
                "This does not necessarily mean ...",
            ],
            "Explain why a social trend is changing.",
            "Analyse one trend through multiple causes, effects and examples.",
        ),
        lesson(
            "Hypothetical Decisions",
            "Explore unreal situations and justify decisions.",
            "Second and third conditionals",
            [
                "If I were in that situation ...",
                "I would probably ...",
                "Had I known ..., I would have ...",
                "The alternative would be ...",
            ],
            "Choose a response to a difficult hypothetical dilemma.",
            "Compare possible decisions and defend the most reasonable one.",
        ),
        lesson(
            "Professional Communication",
            "Communicate requests, updates and concerns professionally.",
            "Indirect language; formal modals",
            [
                "I would like to update you on ...",
                "Could we possibly ...?",
                "I am concerned about ...",
                "May I suggest ...?",
            ],
            "Discuss a delayed project with a supervisor.",
            "Give a professional update, explain a problem and request action.",
        ),
        lesson(
            "Short Presentations",
            "Deliver a clear short presentation with signposting.",
            "Presentation signposting and emphasis",
            [
                "Today I would like to discuss ...",
                "There are three main points.",
                "Let us move on to ...",
                "To sum up ...",
            ],
            "Present an idea to a small student team.",
            "Give a three-minute structured presentation and answer a question.",
        ),
        lesson(
            "Negotiating Solutions",
            "Negotiate priorities and reach a workable compromise.",
            "Conditional offers; diplomatic language",
            [
                "We could agree to ... if ...",
                "Would you be willing to ...?",
                "That might work, provided that ...",
                "Let us meet halfway.",
            ],
            "Negotiate roles and deadlines for a group project.",
            "Reach a compromise while protecting two important priorities.",
        ),
        lesson(
            "Media and Information",
            "Evaluate information sources and explain possible bias.",
            "Reporting verbs; passive; probability",
            [
                "The source claims that ...",
                "This may be biased because ...",
                "It is difficult to verify ...",
                "A more reliable source would ...",
            ],
            "Compare two conflicting reports about one event.",
            "Assess a piece of information for evidence, reliability and bias.",
        ),
        lesson(
            "Education and Learning",
            "Discuss learning methods and propose improvements.",
            "Gerunds/infinitives; complex comparison",
            [
                "An effective way to learn is ...",
                "Students tend to ...",
                "This approach is more effective when ...",
                "I would improve it by ...",
            ],
            "Redesign one part of a university course.",
            "Evaluate a learning method and propose an evidence-based improvement.",
        ),
        lesson(
            "Society and Responsibility",
            "Discuss personal and institutional responsibility.",
            "Modal perfects; obligation and responsibility",
            [
                "Individuals are responsible for ...",
                "Institutions should have ...",
                "It could have been prevented by ...",
                "Responsibility should be shared.",
            ],
            "Debate responsibility for a community problem.",
            "Explain who should act on an issue and defend the division of responsibility.",
        ),
        lesson(
            "Travel Challenges",
            "Resolve unexpected travel problems calmly and precisely.",
            "Polite insistence; reported problems; conditionals",
            [
                "My booking appears to ...",
                "I was informed that ...",
                "What alternatives are available?",
                "I would appreciate a solution.",
            ],
            "Resolve a cancelled booking at an airport or hotel.",
            "Explain a travel problem, evaluate options and agree on a solution.",
        ),
        lesson(
            "Intermediate Review",
            "Speak flexibly across personal, academic and social topics.",
            "Integrated intermediate structures",
            [
                "The key point is ...",
                "To put it another way ...",
                "That depends on ...",
                "Having considered both sides ...",
            ],
            "Move naturally between presentation, discussion and negotiation.",
            "Sustain an extended conversation while explaining and defending ideas.",
        ),
    ],
    5: [
        lesson(
            "Nuanced Opinions",
            "Express qualified opinions without overgeneralising.",
            "Hedging, stance adverbs and concession",
            [
                "To some extent ...",
                "I am inclined to think ...",
                "This is not always the case.",
                "A notable exception is ...",
            ],
            "Discuss a controversial technology policy.",
            "Give a nuanced opinion that includes limits, exceptions and evidence.",
        ),
        lesson(
            "Abstract Ideas",
            "Explain an abstract concept through definitions and examples.",
            "Nominalisation; defining and reformulating",
            [
                "By this, I mean ...",
                "The concept refers to ...",
                "A clear example would be ...",
                "In practical terms ...",
            ],
            "Explain success or freedom to someone with a different view.",
            "Define an abstract concept and explore how its meaning can vary.",
        ),
        lesson(
            "Persuasion",
            "Build a persuasive spoken argument for a specific audience.",
            "Rhetorical structures; emphasis; conditionals",
            [
                "The strongest reason is ...",
                "Consider what would happen if ...",
                "This would not only ..., but also ...",
                "I would urge you to ...",
            ],
            "Persuade a committee to support a student project.",
            "Deliver a persuasive proposal and respond to one objection.",
        ),
        lesson(
            "Formal and Informal Register",
            "Adjust tone and vocabulary to different relationships.",
            "Register, indirectness and phrasal alternatives",
            [
                "Would it be possible to ...?",
                "Do you fancy ...?",
                "I regret to inform you ...",
                "Just wanted to let you know ...",
            ],
            "Communicate the same message to a friend and a manager.",
            "Give two versions of one message and explain the register choices.",
        ),
        lesson(
            "Conflict Resolution",
            "De-escalate disagreement and identify shared interests.",
            "Diplomatic disagreement and reframing",
            [
                "I understand your concern.",
                "It seems we agree that ...",
                "Could we reframe the issue?",
                "A solution acceptable to both sides ...",
            ],
            "Resolve tension between two project teammates.",
            "De-escalate a conflict and guide both sides toward an agreement.",
        ),
        lesson(
            "Leadership and Teamwork",
            "Discuss leadership decisions and team performance.",
            "Causative structures; evaluation language",
            [
                "An effective leader enables ...",
                "The team would benefit from ...",
                "I delegated ... because ...",
                "In retrospect, we should have ...",
            ],
            "Lead a review meeting after a difficult project.",
            "Evaluate a team decision and propose a better leadership approach.",
        ),
        lesson(
            "Trends and Data",
            "Describe trends accurately and interpret their meaning.",
            "Approximation, comparison and trend verbs",
            [
                "There has been a steady increase in ...",
                "The figure remained relatively stable.",
                "This may indicate ...",
                "Compared with the previous period ...",
            ],
            "Explain a simple chart during a meeting.",
            "Describe a trend, compare key points and offer a cautious interpretation.",
        ),
        lesson(
            "Technology and Ethics",
            "Analyse ethical trade-offs in emerging technology.",
            "Complex conditionals; ethical stance language",
            [
                "The ethical concern is ...",
                "The benefit must be weighed against ...",
                "Provided that safeguards exist ...",
                "We should draw the line at ...",
            ],
            "Advise a company considering an AI-based decision system.",
            "Analyse an ethical technology dilemma and recommend safeguards.",
        ),
        lesson(
            "Culture and Identity",
            "Discuss identity while avoiding stereotypes.",
            "Hedging; relative and participle clauses",
            [
                "Identity is shaped by ...",
                "It would be misleading to assume ...",
                "People who share a culture may ...",
                "My perspective has changed because ...",
            ],
            "Discuss cultural identity in an international group.",
            "Explore several influences on identity with examples and qualifications.",
        ),
        lesson(
            "Academic Discussion",
            "Contribute, challenge and clarify ideas in an academic discussion.",
            "Academic stance and reporting language",
            [
                "The argument assumes that ...",
                "Could you elaborate on ...?",
                "I would challenge the idea that ...",
                "This supports the view that ...",
            ],
            "Join a seminar discussion about education and technology.",
            "Present a claim, question another claim and synthesise the discussion.",
        ),
        lesson(
            "Spontaneous Speaking",
            "Organise an unfamiliar response with limited preparation.",
            "Discourse management and repair strategies",
            [
                "My initial reaction is ...",
                "Let me organise my thoughts.",
                "Another way to look at it ...",
                "What I am trying to say is ...",
            ],
            "Respond to unexpected but appropriate discussion prompts.",
            "Speak spontaneously for two minutes and handle follow-up challenges.",
        ),
        lesson(
            "Upper-Intermediate Review",
            "Integrate nuanced argument, professional interaction and spontaneity.",
            "Integrated upper-intermediate structures",
            [
                "The issue is more complex than it appears.",
                "A distinction should be made between ...",
                "That raises the question of ...",
                "Ultimately ...",
            ],
            "Move between seminar discussion, negotiation and presentation.",
            "Sustain a demanding multi-stage conversation with precise reasoning.",
        ),
    ],
    6: [
        lesson(
            "Advanced Argumentation",
            "Construct a rigorous argument and address counterarguments.",
            "Advanced concession, inversion and emphasis",
            [
                "The argument rests on the assumption that ...",
                "Compelling though this may seem ...",
                "A counterargument worth considering ...",
                "What ultimately follows is ...",
            ],
            "Defend a complex proposal before a critical panel.",
            "Present a rigorous argument, rebut two objections and refine your conclusion.",
        ),
        lesson(
            "Critical Analysis",
            "Expose assumptions, limitations and implications in an idea.",
            "Hedging, inference and evaluative clauses",
            [
                "This presupposes that ...",
                "The reasoning overlooks ...",
                "A further implication is ...",
                "The conclusion is only valid if ...",
            ],
            "Critically review an influential claim.",
            "Analyse a claim’s evidence, assumptions, limitations and implications.",
        ),
        lesson(
            "Public Policy Discussion",
            "Evaluate policy options across competing interests.",
            "Policy register; complex cause and condition",
            [
                "The policy is intended to ...",
                "Its unintended consequence may be ...",
                "Stakeholders are likely to ...",
                "A phased approach would ...",
            ],
            "Advise decision-makers on a difficult education policy.",
            "Compare policy options and recommend one with safeguards.",
        ),
        lesson(
            "Complex Hypotheticals",
            "Reason through uncertain scenarios and second-order effects.",
            "Mixed conditionals; modal deduction",
            [
                "Were this to happen ...",
                "It might well have led to ...",
                "Even assuming that ...",
                "A second-order effect would be ...",
            ],
            "Respond to an uncertain future crisis scenario.",
            "Explore several outcomes, dependencies and unintended effects.",
        ),
        lesson(
            "Executive Presentations",
            "Deliver a concise, high-impact professional presentation.",
            "Rhetorical framing, emphasis and synthesis",
            [
                "The decision before us is ...",
                "The evidence points to three priorities.",
                "The strategic implication is ...",
                "My recommendation is therefore ...",
            ],
            "Brief senior decision-makers on a technology project.",
            "Deliver an executive briefing and answer challenging questions.",
        ),
        lesson(
            "Diplomatic Negotiation",
            "Protect interests while maintaining a constructive relationship.",
            "Diplomatic hedging; conditional concessions",
            [
                "We recognise the importance of ...",
                "Our principal concern remains ...",
                "We could make that concession provided ...",
                "This may offer a mutually acceptable path.",
            ],
            "Negotiate an agreement between organisations with conflicting priorities.",
            "Reach a principled agreement through concessions and precise conditions.",
        ),
        lesson(
            "Idiomatic Precision",
            "Use natural idiomatic language without losing clarity or register.",
            "Collocation, idiom, metaphor and register",
            [
                "That is only part of the picture.",
                "We need to strike a balance.",
                "The proposal falls short of ...",
                "It sets a useful precedent.",
            ],
            "Refine an overly literal professional conversation.",
            "Explain a complex issue naturally using precise collocations and controlled idiom.",
        ),
        lesson(
            "Rhetoric and Audience",
            "Adapt message, structure and emotional appeal to an audience.",
            "Rhetorical questions, parallelism and framing",
            [
                "The real question is not whether ..., but how ...",
                "We need clarity, consistency and commitment.",
                "Imagine a situation in which ...",
                "This matters because ...",
            ],
            "Address both students and experts on the same issue.",
            "Deliver two audience-adapted versions of one persuasive message.",
        ),
        lesson(
            "Research Discussion",
            "Explain research methods, findings and uncertainty accurately.",
            "Academic reporting, limitation and cautious claims",
            [
                "The study set out to examine ...",
                "The findings indicate ...",
                "A key limitation is ...",
                "Further research would need to ...",
            ],
            "Discuss a research project with a critical academic.",
            "Explain a study’s question, method, finding, limitation and next step.",
        ),
        lesson(
            "Cross-Cultural Communication",
            "Navigate implicit expectations and repair cultural misunderstanding.",
            "Pragmatic softening and metacommunication",
            [
                "That may be interpreted differently in ...",
                "I did not intend to imply ...",
                "Could we clarify our expectations?",
                "A culturally sensitive approach would ...",
            ],
            "Repair a high-stakes cross-cultural misunderstanding.",
            "Diagnose a misunderstanding and rebuild shared expectations diplomatically.",
        ),
        lesson(
            "Advanced Impromptu Speaking",
            "Develop a coherent sophisticated response with no preparation.",
            "Advanced discourse control and self-repair",
            [
                "There are several layers to this question.",
                "At the risk of simplifying ...",
                "Let me qualify that point.",
                "The broader principle is ...",
            ],
            "Respond to unpredictable abstract and professional prompts.",
            "Deliver and defend an impromptu response with nuance and structure.",
        ),
        lesson(
            "Advanced Capstone",
            "Integrate analysis, persuasion, interaction and reflection.",
            "Flexible command of advanced spoken structures",
            [
                "Let me synthesise the main points.",
                "The strongest objection remains ...",
                "My position has evolved because ...",
                "The most defensible conclusion is ...",
            ],
            "Complete a presentation, critical discussion and negotiation in one session.",
            "Sustain a capstone conversation demonstrating advanced control and adaptability.",
        ),
    ],
}


def task_data(item, level_number):
    min_guided_turns = min(2 + level_number // 2, 4)
    min_roleplay_turns = min(2 + level_number // 2, 4)
    min_free_turns = 1

    phrase_text = ", ".join(item["key_phrases"])

    return [
        {
            "number": 1,
            "task_type": "explanation",
            "title": "Understand the lesson language",
            "instruction": (
                "Learn the most useful language for today’s situation."
            ),
            "coach_guidance": (
                f"Teach the grammar focus '{item['grammar_focus']}' "
                f"and introduce these phrases gradually: {phrase_text}. "
                "First give the student one short diagnostic chance. "
                "If they already demonstrate the target language, do not "
                "reteach or make them repeat memorized sentences. Use simple "
                "Uzbek whenever the student needs an explanation."
            ),
            "success_criteria": (
                "The student understands the target meaning and responds "
                "appropriately to a short comprehension check."
            ),
            "minimum_turns": 1,
        },
        {
            "number": 2,
            "task_type": "guided_practice",
            "title": "Build useful responses",
            "instruction": (
                "Build several personal responses with teacher support."
            ),
            "coach_guidance": (
                "Guide the student one idea at a time. Accept natural "
                "alternatives and adapt follow-ups to the student’s answer. "
                "A single rich independent response may demonstrate several "
                "parts of the objective; do not split it into unnecessary "
                "questions."
            ),
            "success_criteria": (
                f"The student produces relevant connected language that "
                f"supports this objective: {item['objective']}"
            ),
            "minimum_turns": min_guided_turns,
        },
        {
            "number": 3,
            "task_type": "correction",
            "title": "Improve accuracy and naturalness",
            "instruction": (
                "Notice and improve important speaking mistakes."
            ),
            "coach_guidance": (
                "Correct only meaningful errors and ask for an independent "
                "retry. If there is no important error, acknowledge that this "
                "step is already demonstrated and move on immediately. Never "
                "invent an error or force a cosmetic rephrasing."
            ),
            "success_criteria": (
                "The student independently produces accurate target language, "
                "or clearly improves a real error after feedback."
            ),
            "minimum_turns": 2,
        },
        {
            "number": 4,
            "task_type": "roleplay",
            "title": "Use English in a real situation",
            "instruction": item["roleplay_scenario"],
            "coach_guidance": (
                f"Run this adaptive role-play: {item['roleplay_scenario']} "
                "React naturally, do not follow a fixed script, and help in "
                "Uzbek when explicitly requested. End the role-play as soon "
                "as the practical goal has been demonstrated; do not extend "
                "it with unrelated questions."
            ),
            "success_criteria": (
                "The student responds independently, maintains the situation "
                "and achieves the practical communication goal."
            ),
            "minimum_turns": min_roleplay_turns,
        },
        {
            "number": 5,
            "task_type": "free_speaking",
            "title": "Demonstrate the skill independently",
            "instruction": item["final_task"],
            "coach_guidance": (
                "Let the student speak without interruption. Ask at most one "
                "follow-up only when important evidence is missing, then give "
                "concise feedback and clearly say that the lesson can finish."
            ),
            "success_criteria": item["objective"],
            "minimum_turns": min_free_turns,
        },
    ]


class Command(BaseCommand):
    help = (
        "6 daraja, 72 teacher-led dars, tasklar va "
        "stage exam savollarini yaratadi."
    )

    def handle(self, *args, **options):
        self.stdout.write(
            "To‘liq AI-ustoz o‘quv dasturi yaratilmoqda..."
        )

        stages = {}

        for number, name, description in STAGES:
            stage, created = (
                SpeakingStage.objects.update_or_create(
                    number=number,
                    defaults={
                        "name": name,
                        "description": description,
                        "is_active": True,
                    },
                )
            )
            stages[number] = stage

        for (
            number,
            stage_number,
            question_text,
            answer_guidance,
            minimum_sentences,
        ) in PLACEMENT_QUESTIONS:
            PlacementQuestion.objects.update_or_create(
                number=number,
                defaults={
                    "stage": stages[stage_number],
                    "question_text": question_text,
                    "answer_guidance": answer_guidance,
                    "minimum_sentences": minimum_sentences,
                    "is_active": True,
                },
            )

        for stage_number, lessons in CURRICULUM.items():
            stage = stages[stage_number]

            for lesson_number, item in enumerate(
                lessons,
                start=1,
            ):
                lesson_object, created = (
                    Lesson.objects.update_or_create(
                        stage=stage,
                        number=lesson_number,
                        defaults={
                            "title": item["title"],
                            "description": (
                                f"{item['title']} mavzusida "
                                "bosqichma-bosqich speaking mashqi."
                            ),
                            "objective": item["objective"],
                            "grammar_focus": (
                                item["grammar_focus"]
                            ),
                            "key_phrases": item["key_phrases"],
                            "roleplay_scenario": (
                                item["roleplay_scenario"]
                            ),
                            "final_task": item["final_task"],
                            "is_active": True,
                        },
                    )
                )

                for task in task_data(
                    item,
                    stage_number,
                ):
                    LessonTask.objects.update_or_create(
                        lesson=lesson_object,
                        number=task["number"],
                        defaults={
                            "task_type": task["task_type"],
                            "title": task["title"],
                            "instruction": (
                                task["instruction"]
                            ),
                            "coach_guidance": (
                                task["coach_guidance"]
                            ),
                            "success_criteria": (
                                task["success_criteria"]
                            ),
                            "minimum_turns": (
                                task["minimum_turns"]
                            ),
                            "is_required": True,
                            "is_active": True,
                        },
                    )

            exam_source = lessons[:10]
            base_sentences = 2 + stage_number

            for question_number, item in enumerate(
                exam_source,
                start=1,
            ):
                StageExamQuestion.objects.update_or_create(
                    stage=stage,
                    number=question_number,
                    defaults={
                        "question_text": item["final_task"],
                        "answer_guidance": (
                            item["objective"]
                        ),
                        "minimum_sentences": min(
                            base_sentences
                            + (question_number - 1) // 3,
                            10,
                        ),
                        "is_active": True,
                    },
                )

        for profile in Profile.objects.select_related(
            "stage"
        ).exclude(
            stage=None
        ):
            lessons = Lesson.objects.filter(
                stage=profile.stage,
                is_active=True,
            ).order_by("number")

            previous_mastered = True

            for index, lesson_object in enumerate(lessons):
                initial_status = (
                    "available"
                    if index == 0 or previous_mastered
                    else "locked"
                )

                progress, created = (
                    LessonProgress.objects.get_or_create(
                        user=profile.user,
                        lesson=lesson_object,
                        defaults={
                            "status": initial_status,
                        },
                    )
                )

                previous_mastered = (
                    progress.status == "mastered"
                )

        self.stdout.write(
            self.style.SUCCESS(
                "6 daraja, 72 dars va 60 ta stage exam "
                "savoli muvaffaqiyatli yaratildi."
            )
        )
