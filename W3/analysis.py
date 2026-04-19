'''
Adapted from: Dr. Akond Rahman 
Python variable tracking 
Source: https://docs.python.org/3/library/ast.html
'''
import ast 
import os 
import pandas as pd 


def getNodeValue(node):
    if isinstance(node, ast.Constant):
        return node.value
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
        if isinstance(node.operand, ast.Constant) and isinstance(node.operand.value, (int, float)):
            if isinstance(node.op, ast.USub):
                return -node.operand.value
            return node.operand.value
    return ''


def getBinOpDetails(assiTarget, assiValue, element_type = 'SINGLE_ASSIGNMENT' ): 
    '''
    Takes care of element_type = 'SINGLE_ASSIGNMENT', such as, a = 5. Returns an AST node in the form 
    of 'a= 5'
    '''
    
    lhs_var, rhs_var = '', '' 
    var_assignment_list = []

    for target in assiTarget:
        if isinstance(target, ast.Name):
            lhs_var = target.id 
            # print("Variable:" + target.id)  
    if isinstance(assiValue, ast.BinOp):
        operands =  assiValue.left , assiValue.right 
        for op_ in operands:
            op_value = getNodeValue(op_)
            if op_value != '':
                rhs_var = rhs_var + "," + str(op_value)
                # print("Operand:" + op_.id ) 
    else:
        rhs_var = getNodeValue(assiValue)
    if len(lhs_var) > 0:
        var_assignment_list = [( lhs_var, rhs_var , element_type  ) ]
    return var_assignment_list

def getTupAssiDetails(assiTargets, assiValue, element_type = 'TUPLE_ASSIGNMENT' ): 
    '''
    Takes care of element_type = 'TUPLE_ASSIGNMENT', such as, a, b, c = 5, 10, -1. Returns an AST node in the form 
    of 'a, b, c= 5, 10, -1'
    '''
    # print('INSIDE TUPLE')
    var_assignment_list = []
    # print(assiTargets, assiValue)
    # print(dir(assiTarget), dir(assiValue) )
    # print(type(assiTarget), type( assiValue)     )
    if  isinstance(assiValue, ast.Tuple) and isinstance(assiTargets, list):
        target_ = assiTargets[0]
        name_var_as_tuple_dict  =  target_.__dict__ 
        value_var_as_tuple_dict =  assiValue.__dict__ 
        
        name_var_ls, value_var_ls = name_var_as_tuple_dict['elts'], value_var_as_tuple_dict['elts']
        if len(name_var_ls) == len(value_var_ls):
            for name, value in zip(name_var_ls, value_var_ls):
                var_name = ''
                var_value = ''

                # Handle value
                var_value = getNodeValue(value)
                # Handle variable name
                if isinstance(name, ast.Name):
                    var_name = name.id

                var_assignment_list.append((var_name, var_value, element_type))
    return var_assignment_list     

def getCommonAssiDetails(assignDict, elemType):
    assignTargets, assignValue = assignDict['targets'], assignDict['value']
    # a= 5
    # a, b, c = 5, 10, -1
    var_details_bin  = getBinOpDetails( assignTargets, assignValue , elemType ) 
    var_details_tup  = getTupAssiDetails( assignTargets, assignValue , elemType ) 
    return var_details_bin, var_details_tup 

def getVariables(tree_, elemTypeParam):
    '''
    Input: Python parse tree object and the type of elements we want to extract 
    Output: All expressions as list of tuples 
    '''
    final_list  = [] 
    for stmt_ in tree_.body:
        for node_ in ast.walk(stmt_):
            assignDict = node_.__dict__
            if isinstance(node_, ast.Assign)  :
                bin_res, tup_res = getCommonAssiDetails( assignDict, elemTypeParam )
                if len(bin_res) > 0:
                    final_list = final_list + bin_res
                if len(tup_res) > 0: 
                    final_list = final_list + tup_res 
            elif isinstance(node_, ast.AugAssign):
                temp = [] 
                assignTarget, assignValue = assignDict['target'], assignDict['value']
                temp.append( assignTarget )
                var_details = getBinOpDetails( temp , assignValue ) 
                final_list = final_list + var_details 
    return final_list 

def getFunctionAssignments(full_tree):
    call_list = []
    for stmt_ in full_tree.body:
        for node_ in ast.walk(stmt_):
            if isinstance(node_, ast.Assign):
                lhs = ''
                assign_dict = node_.__dict__
                targets, value  =  assign_dict['targets'], assign_dict['value']
                if isinstance(value, ast.Call):
                    funcDict = value.__dict__ 
                    funcName, funcArgs, funcLineNo =  funcDict['func'], funcDict['args'], funcDict['lineno'] 
                    for target in targets:
                        if( isinstance(target, ast.Name) ):
                            lhs = target.id 
                    for x_ in range(len(funcArgs)):
                        funcArg = funcArgs[x_] 
                        if( isinstance(funcArg, ast.Name ) ) and ( isinstance(funcName, ast.Name ) ):
                            call_list.append( ( lhs, funcName.id, funcArg.id, 'FUNC_CALL_ARG:' + str(x_ + 1) )  )
    return call_list 

def giveVarsInIf(body_):
    var_list = [] 
    assign_dict = body_.__dict__ 
    # print(assign_dict)
    if (isinstance( body_, ast.IfExp )  or isinstance( body_, ast.If )):
        if 'body' in assign_dict:
            ifbody  = assign_dict['body'] 
            for bod_elem in ifbody:
                if isinstance(bod_elem, ast.Assign ):
                    assignDict = bod_elem.__dict__ 
                    bin_res, tup_res = getCommonAssiDetails( assignDict, 'FUNC_VAR_ASSIGNMENT' )
                    if len(bin_res) > 0:
                        var_list = var_list + bin_res
                    if len(tup_res) > 0: 
                        var_list = var_list + tup_res 
                elif isinstance(bod_elem, (ast.IfExp, ast.If)):
                    var_list = var_list + giveVarsInIf(bod_elem)
        if 'orelse' in assign_dict:
            orlesebody  = assign_dict['orelse'] 
            if isinstance(orlesebody, list):
                for else_elem in orlesebody:
                    if isinstance(else_elem, ast.Assign):
                        assignDict = else_elem.__dict__
                        bin_res, tup_res = getCommonAssiDetails(assignDict, 'FUNC_VAR_ASSIGNMENT')
                        if len(bin_res) > 0:
                            var_list = var_list + bin_res
                        if len(tup_res) > 0:
                            var_list = var_list + tup_res
                    elif isinstance(else_elem, (ast.IfExp, ast.If)):
                        var_list = var_list + giveVarsInIf(else_elem)
            elif isinstance(orlesebody, (ast.IfExp, ast.If)):
                var_list = var_list + giveVarsInIf(orlesebody)
        return var_list 
    else: 
        return var_list 

    


def getFunctionDefinitions(path2program):
    call_sequence_ls = [] 
    func_var_list = []
    if os.path.exists(path2program):
        full_tree = ast.parse( open( path2program  ).read() )
        # print( ast.dump( full_tree )  )
        for stmt_ in full_tree.body:
            for node_ in ast.walk(stmt_):
                if isinstance(node_, ast.FunctionDef):
                    func_def_dict = node_.__dict__
                    # print(func_def_dict) 
                    func_name, func_args, func_body_parts = func_def_dict['name'], func_def_dict['args'], func_def_dict['body']
                    if(isinstance( func_args, ast.arguments )):
                        arg_index = 1
                        args = func_args.__dict__['args']
                        for arg_ in args:
                            call_sequence_ls.append( (func_name, arg_.__dict__['arg'], 'FUNC_DEFI:' + str(arg_index) ) )
                            arg_index = arg_index + 1
                    #print(func_body_parts)
                    for body_ in func_body_parts:
                        assign_dict = body_.__dict__ 
                        if (isinstance( body_, ast.Assign )):
                            func_var_list = func_var_list + getBinOpDetails( assign_dict['targets'], assign_dict['value'], 'FUNC_SINGLE_ASSIGNMENT' )
                        elif (isinstance( body_, ast.IfExp )  or isinstance( body_, ast.If )):
                            func_var_list = func_var_list + giveVarsInIf(  body_ )


                 
    return call_sequence_ls, func_var_list 


def trackTaint(val2track, df_list_param):
    var_, call_, func_def, func_var = df_list_param[0], df_list_param[1], df_list_param[2], df_list_param[3]

    flow_parts = [str(val2track)]

    # Step 1: Find the variable directly assigned the taint value (e.g. input1 = 1000)
    var_match = var_[var_['RHS'].astype(str) == str(val2track)]
    if var_match.empty:
        return '->'.join(flow_parts)
    origin_var = var_match.iloc[0]['LHS']
    flow_parts.append(origin_var)  # e.g. input1

    # Step 2: Follow through tuple assignments that reference origin_var
    # e.g. val1, val2, op = input1, 5, '*'  =>  find val1 whose RHS contains 'input1'
    def find_next_var(current_var):
        """Find a variable whose RHS references current_var (handles tuple RHS like ',input1')"""
        for _, row in var_.iterrows():
            rhs_parts = str(row['RHS']).split(',')
            rhs_parts = [r.strip() for r in rhs_parts]
            if current_var in rhs_parts and row['LHS'] != current_var:
                return row['LHS']
        return None

    next_var = find_next_var(origin_var)
    if next_var is None:
        return '->'.join(flow_parts)
    flow_parts.append(next_var)  # e.g. val1

    # Step 3: Find the function call where next_var is passed as an argument
    call_match = call_[call_['ARG_NAME'] == next_var]
    if call_match.empty:
        return '->'.join(flow_parts)
    func_name = call_match.iloc[0]['FUNC_NAME']
    arg_type  = call_match.iloc[0]['TYPE']
    if ':' not in arg_type:
        return '->'.join(flow_parts)
    arg_pos = arg_type.split(':')[1]  # e.g. '1'

    # Step 4: Find the matching parameter name in the function definition
    func_def_match = func_def[
        (func_def['FUNC_NAME'] == func_name) &
        (func_def['TYPE'] == 'FUNC_DEFI:' + arg_pos)
    ]
    if func_def_match.empty:
        return '->'.join(flow_parts)
    param_name = func_def_match.iloc[0]['ARG_NAME']
    flow_parts.append(param_name)  # e.g. v1

    # Step 5: Find the result variable inside the function that uses this parameter
    func_var_match = func_var[
        func_var['RHS'].astype(str).apply(lambda x: param_name in x.split(','))
    ]
    if func_var_match.empty:
        return '->'.join(flow_parts)
    result_var = func_var_match.iloc[0]['LHS']
    flow_parts.append(result_var)  # e.g. res

    return '->'.join(flow_parts)
    



def parseTree(result):
    code = 'calc.py'
    with open( code ) as f:
        full_tree = ast.parse( f.read() )
    fullVarList  = getVariables( full_tree, 'VAR_ASSIGNMENT' )
    call_list    = getFunctionAssignments( full_tree )
    funcDefList, funcvarList = getFunctionDefinitions( code )

    var_df      = pd.DataFrame( fullVarList,  columns=['LHS', 'RHS', 'TYPE'] )
    call_df     = pd.DataFrame( call_list,    columns=['LHS', 'FUNC_NAME', 'ARG_NAME', 'TYPE'] )
    func_def_df = pd.DataFrame( funcDefList,  columns=['FUNC_NAME', 'ARG_NAME', 'TYPE'] )
    func_var_df = pd.DataFrame( funcvarList,  columns=['LHS', 'RHS', 'TYPE'] )

    info_df_list = [var_df, call_df, func_def_df, func_var_df]

    # Identify the taint value: the second function-call argument's value in var_df
    call_arg2 = call_df[call_df['TYPE'] == 'FUNC_CALL_ARG:2']
    if call_arg2.empty:
        return ''
    arg_name  = call_arg2.iloc[0]['ARG_NAME']
    var_match = var_df[var_df['LHS'] == arg_name]
    if var_match.empty:
        return ''
    taint_val = var_match.iloc[0]['RHS']

    flow = trackTaint( taint_val, info_df_list )
    return flow + '->' + str(result)


def checkFlow(data, code):
    if not os.path.exists(code):
        return ''

    full_tree = ast.parse(open(code).read())
    fullVarList = getVariables(full_tree, 'VAR_ASSIGNMENT')
    call_list = getFunctionAssignments(full_tree)
    funcDefList, funcvarList = getFunctionDefinitions(code)

    var_df = pd.DataFrame(fullVarList, columns=['LHS', 'RHS', 'TYPE'])
    call_df = pd.DataFrame(call_list, columns=['LHS', 'FUNC_NAME', 'ARG_NAME', 'TYPE'])
    func_def_df = pd.DataFrame(funcDefList, columns=['FUNC_NAME', 'ARG_NAME', 'TYPE'])
    func_var_df = pd.DataFrame(funcvarList, columns=['LHS', 'RHS', 'TYPE'])
    info_df_list = [var_df, call_df, func_def_df, func_var_df]

    flow = trackTaint(data, info_df_list)

    def resolve_value(var_name, depth=0):
        """Recursively resolve a variable name to its literal value."""
        if depth > 10:
            return None
        match = var_df[var_df['LHS'] == var_name]
        if match.empty:
            return None
        rhs = match.iloc[0]['RHS']
        # Strip leading comma from tuple RHS (e.g. ',input1' -> 'input1')
        rhs_clean = str(rhs).lstrip(',').strip()
        # If it's a number, return it directly
        try:
            return int(rhs_clean)
        except ValueError:
            try:
                return float(rhs_clean)
            except ValueError:
                pass
        # Otherwise it's another variable name — recurse
        return resolve_value(rhs_clean, depth + 1)

    result_value = ''
    call_rows = call_df[call_df['TYPE'].astype(str).str.startswith('FUNC_CALL_ARG:')]
    if not call_rows.empty:
        first_func = call_rows.iloc[0]['FUNC_NAME']
        ordered_rows = call_rows[call_rows['FUNC_NAME'] == first_func].copy()
        ordered_rows['ARG_POS'] = ordered_rows['TYPE'].astype(str).str.split(':').str[1].astype(int)
        ordered_rows = ordered_rows.sort_values('ARG_POS')

        args = []
        for _, row in ordered_rows.iterrows():
            val = resolve_value(row['ARG_NAME'])
            if val is None:
                args = []
                break
            args.append(val)

        if args:
            calc_namespace = {}
            exec(open(code).read(), calc_namespace)
            if first_func in calc_namespace and callable(calc_namespace[first_func]):
                result_value = calc_namespace[first_func](*args)

    if result_value == '':
        return flow
    return flow + '->' + str(result_value)

       


if __name__=='__main__':
    input_program = 'W3/calc.py' 
    data2track    = 1000
    print(checkFlow(data2track, input_program))