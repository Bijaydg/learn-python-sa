# def collect_event(event_name, log_stream=None):
#     if log_stream is None:
#         log_stream.append(f"[LOG]: {event_name}")
#     log_stream.write(f"[{event_name}] Event occurred\n")
#     log_stream.flush()
    
    
def collect_event(event_name, log_stream=None):
    if log_stream is None:      # guard clause: no list was passed
        log_stream =[]         # so create a fresh one
    log_stream.append(f"[LOG]: {event_name}")
    return log_stream


print(collect_event("login"))
print(collect_event("click"))
print(collect_event("logout"))

