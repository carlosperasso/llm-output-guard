import json
TYPEMAP={'string':str,'number':(int,float),'integer':int,'boolean':bool,'object':dict,'array':list,'null':type(None)}

def extract_json(text):
 text=text.strip()
 try:return json.loads(text),[]
 except json.JSONDecodeError:
  starts=[i for i,c in enumerate(text) if c in '[{']
  for i in starts:
   for j in range(len(text),i,-1):
    try:return json.loads(text[i:j]),['Removed text outside JSON.']
    except json.JSONDecodeError: pass
  raise ValueError('No valid JSON value found.')

def validate(value,schema,path='$'):
 issues=[]; expected=schema.get('type')
 if expected and not isinstance(value,TYPEMAP[expected]): return [f'{path}: expected {expected}.']
 if isinstance(value,dict):
  req=set(schema.get('required',[])); issues += [f'{path}.{k}: missing required field.' for k in sorted(req-set(value))]
  props=schema.get('properties',{})
  if schema.get('additionalProperties') is False:
   issues += [f'{path}.{k}: unexpected field.' for k in sorted(set(value)-set(props))]
  for k,v in value.items():
   if k in props: issues += validate(v,props[k],f'{path}.{k}')
 if isinstance(value,list) and 'items' in schema:
  for i,v in enumerate(value): issues += validate(v,schema['items'],f'{path}[{i}]')
 if 'enum' in schema and value not in schema['enum']: issues.append(f'{path}: value not in enum.')
 if isinstance(value,(int,float)) and not isinstance(value,bool):
  if 'minimum' in schema and value<schema['minimum']: issues.append(f'{path}: below minimum.')
  if 'maximum' in schema and value>schema['maximum']: issues.append(f'{path}: above maximum.')
 return issues

def guard(text,schema):
 try: value,repairs=extract_json(text)
 except ValueError as e:return {'valid':False,'value':None,'repairs':[],'issues':[str(e)]}
 issues=validate(value,schema)
 return {'valid':not issues,'value':value,'repairs':repairs,'issues':issues}
