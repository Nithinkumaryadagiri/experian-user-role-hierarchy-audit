def audit(users,accounts):
    ids={a['id'] for a in accounts}; issues=[]
    for u in users:
        if u['active'] and u['days_since_login']>180: issues.append({'type':'inactive_user','id':u['id']})
        if not u['role']: issues.append({'type':'missing_role','id':u['id']})
    for a in accounts:
        if a['parent'] and a['parent'] not in ids: issues.append({'type':'orphan_account','id':a['id']})
        if a['parent']==a['id']: issues.append({'type':'self_parent','id':a['id']})
    return issues
def counts(issues):
    out={}
    for i in issues: out[i['type']]=out.get(i['type'],0)+1
    return out
if __name__=='__main__':
    print(audit([{'id':'U1','active':True,'days_since_login':200,'role':'Sales'}],[{'id':'A1','parent':'A9'}]))
