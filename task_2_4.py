def formatter(*args, value='Field', **kwargs):
    result = [f'{value}_{i+1}: {{{i}}}' for i in range(len(args))]
    result+= [f'{k}: {{{k}}}' for k, v in kwargs.items()]
    return '\n'.join(result)