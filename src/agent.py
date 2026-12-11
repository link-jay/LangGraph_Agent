import sys
from graph import *

g.compile().invoke({
    "messages": [
        ("system", combined_system_message),
        ("user", sys.argv[1]),
    ]
})
