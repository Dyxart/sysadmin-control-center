from ldap3 import Server, Connection, ALL

def auth_ad(username, password):
    try:
        srv = Server('dc01.mondomaine.local', get_info=ALL)
        conn = Connection(srv, user=username, password=password, auto_bind=True)
        conn.unbind()
        return True
    except Exception as e:
        print("AD auth error:", e)
        return False

def list_users():
    # FIXME : remplacer par une vraie recherche LDAP paginée
    return ["ADMINISTRATEUR", "user1", "user2", "user3"]
